export interface Order {
  items: Record<string, number>;
  code: string | null;
}

export async function placeOrder(order: Order, base = "http://127.0.0.1:8000"): Promise<number> {
  const response = await fetch(`${base}/api/orders`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(order),
  });
  const data = (await response.json()) as { total_cents?: number; error?: string };
  if (!response.ok || data.total_cents === undefined) {
    throw new Error(data.error ?? "Order failed.");
  }
  return data.total_cents;
}
