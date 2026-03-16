import axios from "axios";
import type {
  InventoryListResponse,
  ImportSummary,
  DashboardData,
  InventoryFilters,
} from "../types/inventory";

const api = axios.create({
  baseURL: "/api",
});

export async function fetchInventory(
  filters: InventoryFilters
): Promise<InventoryListResponse> {
  const params: Record<string, string | number> = {};
  if (filters.search) params.search = filters.search;
  if (filters.category) params.category = filters.category;
  if (filters.warehouse) params.warehouse = filters.warehouse;
  if (filters.stock_status) params.stock_status = filters.stock_status;
  params.sort_by = filters.sort_by;
  params.sort_order = filters.sort_order;
  params.page = filters.page;
  params.page_size = filters.page_size;

  const { data } = await api.get<InventoryListResponse>("/inventory", {
    params,
  });
  return data;
}

export async function fetchCategories(): Promise<string[]> {
  const { data } = await api.get<string[]>("/inventory/categories");
  return data;
}

export async function fetchWarehouses(): Promise<string[]> {
  const { data } = await api.get<string[]>("/inventory/warehouses");
  return data;
}

export async function fetchDashboard(): Promise<DashboardData[]> {
  const { data } = await api.get<DashboardData[]>("/inventory/dashboard");
  return data;
}

export async function importCsv(file: File): Promise<ImportSummary> {
  const formData = new FormData();
  formData.append("file", file);
  const { data } = await api.post<ImportSummary>("/inventory/import", formData);
  return data;
}
