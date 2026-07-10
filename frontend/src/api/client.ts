import { getApiBaseUrl } from "./config";
import type { AlertItem, DashboardData, FileItem } from "../types";

class ApiError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "ApiError";
  }
}

async function parseResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    throw new ApiError("Не удалось выполнить запрос");
  }

  return response.json() as Promise<T>;
}

export async function fetchDashboard(): Promise<DashboardData> {
  const response = await fetch(`${getApiBaseUrl()}/dashboard`, { cache: "no-store" });
  return parseResponse<DashboardData>(response);
}

export async function fetchFiles(): Promise<FileItem[]> {
  const response = await fetch(`${getApiBaseUrl()}/files`, { cache: "no-store" });
  return parseResponse<FileItem[]>(response);
}

export async function fetchAlerts(): Promise<AlertItem[]> {
  const response = await fetch(`${getApiBaseUrl()}/alerts`, { cache: "no-store" });
  return parseResponse<AlertItem[]>(response);
}

export async function uploadFile(title: string, file: File): Promise<FileItem> {
  const formData = new FormData();
  formData.append("title", title);
  formData.append("file", file);

  const response = await fetch(`${getApiBaseUrl()}/files`, {
    method: "POST",
    body: formData,
  });

  return parseResponse<FileItem>(response);
}
