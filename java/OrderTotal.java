import java.util.Map;

public class OrderTotal {
    private static final Map<Integer, Long> PRICES = Map.of(1001, 99999L, 1002, 1999L, 1003, 24999L);

    static long total(Map<Integer, Integer> items, int percent) {
        long subtotal = 0;
        for (var item : items.entrySet()) {
            Long price = PRICES.get(item.getKey());
            if (price == null || item.getValue() < 1) {
                throw new IllegalArgumentException("Invalid item: " + item.getKey());
            }
            subtotal += price * item.getValue();
        }
        return (subtotal * (100 - percent) + 50) / 100;
    }

    public static void main(String[] args) {
        long cents = total(Map.of(1001, 1, 1002, 2), 10);
        System.out.printf("$%d.%02d%n", cents / 100, cents % 100);
    }
}
