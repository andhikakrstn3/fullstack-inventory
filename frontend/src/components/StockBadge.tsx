import { Badge } from "@mantine/core";

interface Props {
  status: "In Stock" | "Low Stock" | "Out of Stock";
}

const colorMap = {
  "In Stock": "green",
  "Low Stock": "yellow",
  "Out of Stock": "red",
};

export default function StockBadge({ status }: Props) {
  return (
    <Badge color={colorMap[status]} variant="filled" size="sm">
      {status}
    </Badge>
  );
}
