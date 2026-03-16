import { useState } from "react";
import { Modal, Button, Text, Stack } from "@mantine/core";
import { Dropzone } from "@mantine/dropzone";
import { IconUpload, IconFile, IconX } from "@tabler/icons-react";
import { importCsv } from "../api/client";
import type { ImportSummary as ImportSummaryType } from "../types/inventory";
import ImportSummary from "./ImportSummary";

interface Props {
  opened: boolean;
  onClose: () => void;
  onImportDone: () => void;
}

export default function BulkImportModal({ opened, onClose, onImportDone }: Props) {
  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState<ImportSummaryType | null>(null);

  const handleDrop = async (files: File[]) => {
    if (files.length === 0) return;
    setLoading(true);
    setSummary(null);
    try {
      const result = await importCsv(files[0]);
      setSummary(result);
      onImportDone();
    } catch (err) {
      console.error("Import failed:", err);
    } finally {
      setLoading(false);
    }
  };

  const handleClose = () => {
    setSummary(null);
    onClose();
  };

  return (
    <Modal opened={opened} onClose={handleClose} title="Bulk Import CSV" size="lg">
      <Stack>
        <Dropzone
          onDrop={handleDrop}
          accept={{ "text/csv": [".csv"] }}
          maxFiles={1}
          loading={loading}
        >
          <Stack align="center" justify="center" gap="sm" mih={120}>
            <Dropzone.Accept>
              <IconUpload size={40} stroke={1.5} />
            </Dropzone.Accept>
            <Dropzone.Reject>
              <IconX size={40} stroke={1.5} />
            </Dropzone.Reject>
            <Dropzone.Idle>
              <IconFile size={40} stroke={1.5} />
            </Dropzone.Idle>
            <Text size="sm" c="dimmed">
              Drag a CSV file here or click to select
            </Text>
            <Text size="xs" c="dimmed">
              Columns: sku, warehouse, transaction_type, quantity, timestamp
            </Text>
          </Stack>
        </Dropzone>

        {summary && <ImportSummary summary={summary} />}

        <Button variant="subtle" onClick={handleClose}>
          Close
        </Button>
      </Stack>
    </Modal>
  );
}
