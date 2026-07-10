from fastapi import APIRouter, File, Form, UploadFile
from fastapi.responses import FileResponse
from starlette import status

from src.api.dependencies import FileServiceDep
from src.schemas import FileItem, FileUpdate
from src.tasks.file_processing import process_uploaded_file

router = APIRouter(prefix="/files", tags=["files"])


@router.get("", response_model=list[FileItem])
async def list_files(file_service: FileServiceDep):
  return await file_service.list_files()


@router.post("", response_model=FileItem, status_code=status.HTTP_201_CREATED)
async def create_file(
  file_service: FileServiceDep,
  title: str = Form(...),
  file: UploadFile = File(...),
):
  file_item = await file_service.create_file(title=title, upload_file=file)
  process_uploaded_file.delay(file_item.id)
  return file_item


@router.get("/{file_id}", response_model=FileItem)
async def get_file(file_id: str, file_service: FileServiceDep):
  return await file_service.get_file(file_id)


@router.patch("/{file_id}", response_model=FileItem)
async def update_file(file_id: str, payload: FileUpdate, file_service: FileServiceDep):
  return await file_service.update_file(file_id=file_id, title=payload.title)


@router.get("/{file_id}/download")
async def download_file(file_id: str, file_service: FileServiceDep):
  file_item, stored_path = await file_service.get_download_path(file_id)
  return FileResponse(
    path=stored_path,
    media_type=file_item.mime_type,
    filename=file_item.original_name,
  )


@router.delete("/{file_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_file(file_id: str, file_service: FileServiceDep):
  await file_service.delete_file(file_id)
