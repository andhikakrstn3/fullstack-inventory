export interface InventoryItem {
  item_id: number;
  sku: string;
  name: string;
  category: string;
  warehouse: string;
  quantity_on_hand: number;
  reorder_threshold: number;
  last_updated: string;
  stock_status: "In Stock" | "Low Stock" | "Out of Stock";
}

export interface InventoryListResponse {
  items: InventoryItem[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface ImportError {
  row: number;
  message: string;
}

export interface ImportSummary {
  total_rows: number;
  accepted: number;
  rejected: number;
  errors: ImportError[];
  batch_id: string;
}

export interface DashboardData {
  category: string;
  total_quantity: number;
  item_count: number;
}

export interface InventoryFilters {
  search: string;
  category: string;
  warehouse: string;
  stock_status: string;
  sort_by: string;
  sort_order: string;
  page: number;
  page_size: number;
}
