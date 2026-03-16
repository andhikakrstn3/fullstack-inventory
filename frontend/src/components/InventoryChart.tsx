import { Paper, Title } from "@mantine/core";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import type { DashboardData } from "../types/inventory";

interface Props {
  data: DashboardData[];
}

export default function InventoryChart({ data }: Props) {
  if (data.length === 0) return null;

  return (
    <Paper p="md" withBorder>
      <Title order={4} mb="md">
        Quantity Distribution by Category
      </Title>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="category" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="total_quantity" fill="#228be6" name="Total Quantity" />
          <Bar dataKey="item_count" fill="#40c057" name="Item Count" />
        </BarChart>
      </ResponsiveContainer>
    </Paper>
  );
}
