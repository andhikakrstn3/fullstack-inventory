import { useState, useEffect, useCallback } from "react";
import type {
  InventoryListResponse,
  InventoryFilters,
  DashboardData,
} from "../types/inventory";
import {
  fetchInventory,
  fetchCategories,
  fetchWarehouses,
  fetchDashboard,
} from "../api/client";

const DEFAULT_FILTERS: InventoryFilters = {
  search: "",
  category: "",
  warehouse: "",
  stock_status: "",
  sort_by: "name",
  sort_order: "asc",
  page: 1,
  page_size: 20,
};

export function useInventory() {
  const [filters, setFilters] = useState<InventoryFilters>(DEFAULT_FILTERS);
  const [data, setData] = useState<InventoryListResponse | null>(null);
  const [categories, setCategories] = useState<string[]>([]);
  const [warehouses, setWarehouses] = useState<string[]>([]);
  const [dashboard, setDashboard] = useState<DashboardData[]>([]);
  const [loading, setLoading] = useState(false);

  const loadInventory = useCallback(async () => {
    setLoading(true);
    try {
      const result = await fetchInventory(filters);
      setData(result);
    } catch (err) {
      console.error("Failed to fetch inventory:", err);
    } finally {
      setLoading(false);
    }
  }, [filters]);

  const loadMeta = useCallback(async () => {
    try {
      const [cats, whs, dash] = await Promise.all([
        fetchCategories(),
        fetchWarehouses(),
        fetchDashboard(),
      ]);
      setCategories(cats);
      setWarehouses(whs);
      setDashboard(dash);
    } catch (err) {
      console.error("Failed to fetch metadata:", err);
    }
  }, []);

  useEffect(() => {
    loadInventory();
  }, [loadInventory]);

  useEffect(() => {
    loadMeta();
  }, [loadMeta]);

  const updateFilter = (key: keyof InventoryFilters, value: string | number) => {
    setFilters((prev) => ({ ...prev, [key]: value, page: key === "page" ? (value as number) : 1 }));
  };

  const setSort = (column: string) => {
    setFilters((prev) => ({
      ...prev,
      sort_by: column,
      sort_order: prev.sort_by === column && prev.sort_order === "asc" ? "desc" : "asc",
    }));
  };

  const setPage = (page: number) => {
    setFilters((prev) => ({ ...prev, page }));
  };

  const refresh = () => {
    loadInventory();
    loadMeta();
  };

  return {
    data,
    filters,
    categories,
    warehouses,
    dashboard,
    loading,
    updateFilter,
    setSort,
    setPage,
    refresh,
  };
}
