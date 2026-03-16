import { useState } from "react";
import { Stack, Button, Group } from "@mantine/core";
import { IconUpload } from "@tabler/icons-react";
import { useInventory } from "../hooks/useInventory";
import InventoryFilters from "../components/InventoryFilters";
import InventoryTable from "../components/InventoryTable";
import InventoryChart from "../components/InventoryChart";
import BulkImportModal from "../components/BulkImportModal";

export default function InventoryPage() {
  const {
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
  } = useInventory();

  const [importOpened, setImportOpened] = useState(false);

  return (
    <Stack>
      <Group justify="space-between">
        <InventoryFilters
          filters={filters}
          categories={categories}
          warehouses={warehouses}
          onFilterChange={updateFilter}
        />
        <Button
          leftSection={<IconUpload size={16} />}
          onClick={() => setImportOpened(true)}
        >
          Import CSV
        </Button>
      </Group>

      <InventoryTable
        items={data?.items ?? []}
        total={data?.total ?? 0}
        page={data?.page ?? 1}
        totalPages={data?.total_pages ?? 1}
        filters={filters}
        loading={loading}
        onSort={setSort}
        onPageChange={setPage}
      />

      <InventoryChart data={dashboard} />

      <BulkImportModal
        opened={importOpened}
        onClose={() => setImportOpened(false)}
        onImportDone={refresh}
      />
    </Stack>
  );
}
