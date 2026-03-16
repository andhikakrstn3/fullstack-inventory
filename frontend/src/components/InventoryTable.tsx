import { Table, Group, Pagination, Text, UnstyledButton, Center, LoadingOverlay, Box } from "@mantine/core";
import { IconChevronUp, IconChevronDown, IconSelector } from "@tabler/icons-react";
import type { InventoryItem, InventoryFilters } from "../types/inventory";
import StockBadge from "./StockBadge";

interface Props {
  items: InventoryItem[];
  total: number;
  page: number;
  totalPages: number;
  filters: InventoryFilters;
  loading: boolean;
  onSort: (column: string) => void;
  onPageChange: (page: number) => void;
}

const COLUMNS = [
  { key: "item_id", label: "ID", sortable: false },
  { key: "sku", label: "SKU", sortable: true },
  { key: "name", label: "Name", sortable: true },
  { key: "category", label: "Category", sortable: true },
  { key: "warehouse", label: "Warehouse", sortable: true },
  { key: "quantity_on_hand", label: "Quantity", sortable: true },
  { key: "reorder_threshold", label: "Reorder Threshold", sortable: false },
  { key: "stock_status", label: "Status", sortable: false },
  { key: "last_updated", label: "Last Updated", sortable: true },
];

function SortIcon({ column, sortBy, sortOrder }: { column: string; sortBy: string; sortOrder: string }) {
  if (sortBy !== column) return <IconSelector size={14} />;
  return sortOrder === "asc" ? <IconChevronUp size={14} /> : <IconChevronDown size={14} />;
}

export default function InventoryTable({
  items,
  total,
  page,
  totalPages,
  filters,
  loading,
  onSort,
  onPageChange,
}: Props) {
  return (
    <Box pos="relative">
      <LoadingOverlay visible={loading} />
      <Table striped highlightOnHover>
        <Table.Thead>
          <Table.Tr>
            {COLUMNS.map((col) => (
              <Table.Th key={col.key}>
                <UnstyledButton onClick={() => col.sortable && onSort(col.key)}>
                  <Group gap={4}>
                    <Text fw={600} size="sm">{col.label}</Text>
                    {col.sortable && (
                      <Center>
                        <SortIcon column={col.key} sortBy={filters.sort_by} sortOrder={filters.sort_order} />
                      </Center>
                    )}
                  </Group>
                </UnstyledButton>
              </Table.Th>
            ))}
          </Table.Tr>
        </Table.Thead>
        <Table.Tbody>
          {items.map((item) => (
            <Table.Tr key={item.item_id}>
              <Table.Td>{item.item_id}</Table.Td>
              <Table.Td>{item.sku}</Table.Td>
              <Table.Td>{item.name}</Table.Td>
              <Table.Td>{item.category}</Table.Td>
              <Table.Td>{item.warehouse}</Table.Td>
              <Table.Td>{item.quantity_on_hand}</Table.Td>
              <Table.Td>{item.reorder_threshold}</Table.Td>
              <Table.Td>
                <StockBadge status={item.stock_status} />
              </Table.Td>
              <Table.Td>{new Date(item.last_updated).toLocaleDateString()}</Table.Td>
            </Table.Tr>
          ))}
          {items.length === 0 && (
            <Table.Tr>
              <Table.Td colSpan={9}>
                <Text ta="center" c="dimmed" py="md">No items found</Text>
              </Table.Td>
            </Table.Tr>
          )}
        </Table.Tbody>
      </Table>
      <Group justify="space-between" mt="md">
        <Text size="sm" c="dimmed">
          Showing {items.length} of {total} items
        </Text>
        <Pagination total={totalPages} value={page} onChange={onPageChange} />
      </Group>
    </Box>
  );
}
