import { Group, TextInput, Select } from "@mantine/core";
import { IconSearch } from "@tabler/icons-react";
import type { InventoryFilters as FiltersType } from "../types/inventory";

interface Props {
  filters: FiltersType;
  categories: string[];
  warehouses: string[];
  onFilterChange: (key: keyof FiltersType, value: string | number) => void;
}

const STOCK_STATUSES = ["In Stock", "Low Stock", "Out of Stock"];

export default function InventoryFilters({
  filters,
  categories,
  warehouses,
  onFilterChange,
}: Props) {
  return (
    <Group mb="md" grow>
      <TextInput
        placeholder="Search by name or SKU..."
        leftSection={<IconSearch size={16} />}
        value={filters.search}
        onChange={(e) => onFilterChange("search", e.currentTarget.value)}
      />
      <Select
        placeholder="Category"
        data={categories}
        value={filters.category || null}
        onChange={(val) => onFilterChange("category", val || "")}
        clearable
      />
      <Select
        placeholder="Warehouse"
        data={warehouses}
        value={filters.warehouse || null}
        onChange={(val) => onFilterChange("warehouse", val || "")}
        clearable
      />
      <Select
        placeholder="Stock Status"
        data={STOCK_STATUSES}
        value={filters.stock_status || null}
        onChange={(val) => onFilterChange("stock_status", val || "")}
        clearable
      />
    </Group>
  );
}
