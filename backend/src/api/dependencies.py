from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_session
from src.services.alert_service import AlertService
from src.services.file_processing_service import FileProcessingService
from src.services.file_service import FileService
from src.storage.file_storage import FileStorage


async def get_db_session() -> AsyncGenerator[AsyncSession]:
  async for session in get_session():
    yield session


SessionDep = Annotated[AsyncSession, Depends(get_db_session)]


def get_file_service(session: SessionDep) -> FileService:
  return FileService(session, FileStorage())


def get_alert_service(session: SessionDep) -> AlertService:
  return AlertService(session)


def get_dashboard_service(session: SessionDep) -> FileProcessingService:
  return FileProcessingService(session, FileStorage())

FileServiceDep = Annotated[FileService, Depends(get_file_service)]
AlertServiceDep = Annotated[AlertService, Depends(get_alert_service)]
DashboardServiceDep = Annotated[FileProcessingService, Depends(get_dashboard_service)]
