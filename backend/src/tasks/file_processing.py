from src.database import async_session_maker
from src.services.file_processing_service import FileProcessingService
from src.storage.file_storage import FileStorage
from src.tasks.celery_app import celery_app, run_in_worker_loop


async def _process_uploaded_file(file_id: str) -> None:
  async with async_session_maker() as session:
    processor = FileProcessingService(session, FileStorage())
    await processor.process_file(file_id)


@celery_app.task
def process_uploaded_file(file_id: str) -> None:
  run_in_worker_loop(_process_uploaded_file(file_id))
