from fastapi import APIRouter

from src.api.dependencies import DashboardServiceDep
from src.schemas import DashboardResponse

router = APIRouter(tags=["dashboard"])


@router.get("/dashboard", response_model=DashboardResponse)
async def get_dashboard(dashboard_service: DashboardServiceDep):
  files, alerts = await dashboard_service.list_dashboard()
  return DashboardResponse(files=files, alerts=alerts)
