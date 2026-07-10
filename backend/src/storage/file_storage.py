from pathlib import Path

from fastapi import UploadFile

from src.config import get_settings


class FileStorage:
  def __init__(self, base_dir: Path | None = None) -> None:
    self.base_dir = base_dir or get_settings().storage_dir
    self.base_dir.mkdir(parents=True, exist_ok=True)

  def build_path(self, stored_name: str) -> Path:
    return self.base_dir / stored_name

  async def save(self, stored_name: str, upload_file: UploadFile) -> tuple[Path, int]:
    stored_path = self.build_path(stored_name)
    size = 0
    with stored_path.open("wb") as destination:
      while chunk := await upload_file.read(1024 * 1024):
        if not chunk:
          break
        size += len(chunk)
        destination.write(chunk)
    return stored_path, size

  def read_bytes(self, stored_name: str) -> bytes:
    return self.build_path(stored_name).read_bytes()

  def read_text(self, stored_name: str) -> str:
    return self.build_path(stored_name).read_text(encoding="utf-8", errors="ignore")

  def exists(self, stored_name: str) -> bool:
    return self.build_path(stored_name).exists()

  def delete(self, stored_name: str) -> None:
    stored_path = self.build_path(stored_name)
    if stored_path.exists():
      stored_path.unlink()
