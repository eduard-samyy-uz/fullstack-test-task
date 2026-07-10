from sqlalchemy.ext.asyncio import AsyncSession

from src.repositories.alert_repository import AlertRepository


class AlertService:
  def __init__(self, session: AsyncSession) -> None:
    self.repository = AlertRepository(session)

  async def list_alerts(self) -> list:
    return await self.repository.list_all()
