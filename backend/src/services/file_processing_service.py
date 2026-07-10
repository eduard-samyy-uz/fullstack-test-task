from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models import Alert, StoredFile
from src.repositories.alert_repository import AlertRepository
from src.services.file_processor import build_alert, extract_metadata, scan_file
from src.storage.file_storage import FileStorage


class FileProcessingService:
  def __init__(self, session: AsyncSession, storage: FileStorage | None = None) -> None:
    self.session = session
    self.storage = storage or FileStorage()
    self.alert_repository = AlertRepository(session)

  async def process_file(self, file_id: str) -> None:
    file_item = await self.session.get(StoredFile, file_id)
    if not file_item:
      return

    file_item.processing_status = "processing"
    scan_status, scan_details, requires_attention = scan_file(file_item)
    file_item.scan_status = scan_status
    file_item.scan_details = scan_details
    file_item.requires_attention = requires_attention

    if not self.storage.exists(file_item.stored_name):
      file_item.processing_status = "failed"
      file_item.scan_status = file_item.scan_status or "failed"
      file_item.scan_details = "stored file not found during metadata extraction"
      await self.session.commit()
      await self.alert_repository.add(build_alert(file_item))
      return

    raw_content: bytes | None = None
    if file_item.mime_type.startswith("text/") or file_item.mime_type == "application/pdf":
      raw_content = self.storage.read_bytes(file_item.stored_name)

    file_item.metadata_json = extract_metadata(file_item, self.storage, raw_content)
    file_item.processing_status = "processed"
    await self.session.commit()

    await self.alert_repository.add(build_alert(file_item))

  async def list_dashboard(self) -> tuple[list[StoredFile], list[Alert]]:
    files_result = await self.session.execute(
      select(StoredFile).order_by(StoredFile.created_at.desc())
    )
    alerts_result = await self.session.execute(
      select(Alert).order_by(Alert.created_at.desc())
    )
    return list(files_result.scalars().all()), list(alerts_result.scalars().all())
