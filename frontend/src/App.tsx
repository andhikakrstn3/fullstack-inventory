import { Container, Title } from "@mantine/core";
import InventoryPage from "./pages/InventoryPage";

export default function App() {
  return (
    <Container size="xl" py="md">
      <Title order={1} mb="lg">
        Inventory Management
      </Title>
      <InventoryPage />
    </Container>
  );
}
