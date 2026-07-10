from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette import status

from src.api.routes.alerts import router as alerts_router
from src.api.routes.dashboard import router as dashboard_router
from src.api.routes.files import router as files_router
from src.config import get_settings
from src.exceptions import AppError, NotFoundError, ValidationError

settings = get_settings()

app = FastAPI()
app.add_middleware(
  CORSMiddleware,
  allow_origins=settings.cors_origins,
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

app.include_router(files_router)
app.include_router(alerts_router)
app.include_router(dashboard_router)


@app.exception_handler(NotFoundError)
async def not_found_handler(_: Request, exc: NotFoundError) -> JSONResponse:
  return JSONResponse(
    status_code=status.HTTP_404_NOT_FOUND,
    content={"detail": exc.message},
  )


@app.exception_handler(ValidationError)
async def validation_handler(_: Request, exc: ValidationError) -> JSONResponse:
  return JSONResponse(
    status_code=status.HTTP_400_BAD_REQUEST,
    content={"detail": exc.message},
  )


@app.exception_handler(AppError)
async def app_error_handler(_: Request, exc: AppError) -> JSONResponse:
  return JSONResponse(
    status_code=status.HTTP_400_BAD_REQUEST,
    content={"detail": exc.message},
  )
