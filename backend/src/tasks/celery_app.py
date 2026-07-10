import asyncio

from celery import Celery

from src.config import get_settings

settings = get_settings()
celery_app = Celery("file_tasks", broker=settings.redis_url, backend=settings.redis_url)

_worker_loop: asyncio.AbstractEventLoop | None = None


def run_in_worker_loop(coroutine):
  global _worker_loop
  if _worker_loop is None or _worker_loop.is_closed():
    _worker_loop = asyncio.new_event_loop()
    asyncio.set_event_loop(_worker_loop)
  return _worker_loop.run_until_complete(coroutine)


from src.tasks import file_processing as _file_processing  # noqa: E402, F401
