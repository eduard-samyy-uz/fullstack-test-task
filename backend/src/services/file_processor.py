from pathlib import Path

from src.models import Alert, StoredFile
from src.storage.file_storage import FileStorage

SUSPICIOUS_EXTENSIONS = {".exe", ".bat", ".cmd", ".sh", ".js"}
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024


def scan_file(file_item: StoredFile) -> tuple[str, str, bool]:
  reasons: list[str] = []
  extension = Path(file_item.original_name).suffix.lower()

  if extension in SUSPICIOUS_EXTENSIONS:
    reasons.append(f"suspicious extension {extension}")

  if file_item.size > MAX_FILE_SIZE_BYTES:
    reasons.append("file is larger than 10 MB")

  if extension == ".pdf" and file_item.mime_type not in {
    "application/pdf",
    "application/octet-stream",
  }:
    reasons.append("pdf extension does not match mime type")

  scan_status = "suspicious" if reasons else "clean"
  scan_details = ", ".join(reasons) if reasons else "no threats found"
  return scan_status, scan_details, bool(reasons)


def extract_metadata(file_item: StoredFile, storage: FileStorage, raw_content: bytes | None = None) -> dict:
  metadata = {
    "extension": Path(file_item.original_name).suffix.lower(),
    "size_bytes": file_item.size,
    "mime_type": file_item.mime_type,
  }

  if file_item.mime_type.startswith("text/"):
    content = raw_content.decode("utf-8", errors="ignore") if raw_content is not None else storage.read_text(file_item.stored_name)
    metadata["line_count"] = len(content.splitlines())
    metadata["char_count"] = len(content)
  elif file_item.mime_type == "application/pdf":
    content = raw_content if raw_content is not None else storage.read_bytes(file_item.stored_name)
    metadata["approx_page_count"] = max(content.count(b"/Type /Page"), 1)

  return metadata


def build_alert(file_item: StoredFile) -> Alert:
  if file_item.processing_status == "failed":
    return Alert(file_id=file_item.id, level="critical", message="File processing failed")

  if file_item.requires_attention:
    return Alert(
      file_id=file_item.id,
      level="warning",
      message=f"File requires attention: {file_item.scan_details}",
    )

  return Alert(file_id=file_item.id, level="info", message="File processed successfully")
