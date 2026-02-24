import java.io.*;
import java.util.*;

public class Q100InventoryManagementSystem {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String stockLine = br.readLine();
        String updateLine = br.readLine();
        if (stockLine == null || updateLine == null) return;
        int restockLevel = 5;
        int restockAmount = 10;
        String line3 = br.readLine();
        String line4 = br.readLine();
        if (line3 != null && !line3.trim().isEmpty()) restockLevel = Integer.parseInt(line3.trim());
        if (line4 != null && !line4.trim().isEmpty()) restockAmount = Integer.parseInt(line4.trim());

        LinkedHashMap<String, Integer> stock = parseStock(stockLine);
        LinkedHashMap<String, Integer> updates = parseStock(updateLine);

        for (Map.Entry<String, Integer> e : updates.entrySet()) {
            stock.put(e.getKey(), stock.getOrDefault(e.getKey(), 0) + e.getValue());
        }

        ArrayList<String> restocked = new ArrayList<>();
        for (String key : new ArrayList<>(stock.keySet())) {
            int qty = stock.get(key);
            if (qty < restockLevel) {
                stock.put(key, qty + restockAmount);
                restocked.add(key);
            }
        }

        int total = 0;
        StringBuilder sb = new StringBuilder();
        for (Map.Entry<String, Integer> e : stock.entrySet()) {
            sb.append(e.getKey()).append(':').append(e.getValue()).append('
');
            total += e.getValue();
        }
        if (!restocked.isEmpty()) sb.append("restocked:").append(String.join(" ", restocked)).append('
');
        sb.append("total:").append(total);
        System.out.print(sb.toString());
    }

    static LinkedHashMap<String, Integer> parseStock(String line) {
        LinkedHashMap<String, Integer> map = new LinkedHashMap<>();
        if (line == null || line.trim().isEmpty()) return map;
        String[] parts = line.trim().split("\s+");
        for (String p : parts) {
            int idx = p.indexOf(':');
            if (idx > 0) {
                String k = p.substring(0, idx);
                int v = Integer.parseInt(p.substring(idx + 1));
                map.put(k, v);
            }
        }
        return map;
    }
}
