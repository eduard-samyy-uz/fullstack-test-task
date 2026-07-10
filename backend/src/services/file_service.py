from pathlib import Path
from uuid import uuid4

import mimetypes

from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from src.exceptions import NotFoundError, ValidationError
from src.models import StoredFile
from src.repositories.file_repository import FileRepository
from src.storage.file_storage import FileStorage


class FileService:
  def __init__(self, session: AsyncSession, storage: FileStorage | None = None) -> None:
    self.repository = FileRepository(session)
    self.storage = storage or FileStorage()

  async def list_files(self) -> list[StoredFile]:
    return await self.repository.list_all()

  async def get_file(self, file_id: str) -> StoredFile:
    file_item = await self.repository.get(file_id)
    if not file_item:
      raise NotFoundError("File not found")
    return file_item

  async def create_file(self, title: str, upload_file: UploadFile) -> StoredFile:
    file_id = str(uuid4())
    suffix = Path(upload_file.filename or "").suffix
    stored_name = f"{file_id}{suffix}"

    _, size = await self.storage.save(stored_name, upload_file)
    if size == 0:
      self.storage.delete(stored_name)
      raise ValidationError("File is empty")

    file_item = StoredFile(
      id=file_id,
      title=title,
      original_name=upload_file.filename or stored_name,
      stored_name=stored_name,
      mime_type=(
        upload_file.content_type
        or mimetypes.guess_type(stored_name)[0]
        or "application/octet-stream"
      ),
      size=size,
      processing_status="uploaded",
    )
    return await self.repository.add(file_item)

  async def update_file(self, file_id: str, title: str) -> StoredFile:
    file_item = await self.get_file(file_id)
    file_item.title = title
    return await self.repository.save(file_item)

  async def delete_file(self, file_id: str) -> None:
    file_item = await self.get_file(file_id)
    self.storage.delete(file_item.stored_name)
    await self.repository.delete(file_item)

  async def get_download_path(self, file_id: str) -> tuple[StoredFile, Path]:
    file_item = await self.get_file(file_id)
    stored_path = self.storage.build_path(file_item.stored_name)
    if not stored_path.exists():
      raise NotFoundError("Stored file not found")
    return file_item, stored_path
