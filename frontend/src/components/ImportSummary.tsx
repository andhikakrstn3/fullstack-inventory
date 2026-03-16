import { Alert, List, Text, Group, Badge } from "@mantine/core";
import { IconCheck, IconAlertCircle } from "@tabler/icons-react";
import type { ImportSummary as ImportSummaryType } from "../types/inventory";

interface Props {
  summary: ImportSummaryType;
}

export default function ImportSummary({ summary }: Props) {
  return (
    <>
      <Group mb="sm">
        <Badge color="blue">Batch: {summary.batch_id}</Badge>
        <Badge color="gray">Total: {summary.total_rows}</Badge>
        <Badge color="green">Accepted: {summary.accepted}</Badge>
        <Badge color="red">Rejected: {summary.rejected}</Badge>
      </Group>

      {summary.accepted > 0 && (
        <Alert icon={<IconCheck size={16} />} color="green" mb="sm">
          {summary.accepted} transaction(s) applied successfully.
        </Alert>
      )}

      {summary.errors.length > 0 && (
        <Alert icon={<IconAlertCircle size={16} />} color="red" title="Errors">
          <List size="sm">
            {summary.errors.map((err, i) => (
              <List.Item key={i}>
                <Text size="sm">
                  Row {err.row}: {err.message}
                </Text>
              </List.Item>
            ))}
          </List>
        </Alert>
      )}
    </>
  );
}
