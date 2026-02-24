import java.io.*;
import java.util.*;

public class Q80SortDictByValues {
    public static void main(String[] args) throws Exception {
        String line = new BufferedReader(new InputStreamReader(System.in)).readLine();
        if (line == null || line.trim().isEmpty()) return;
        Map<String, String> map = new LinkedHashMap<>();
        String[] parts = line.trim().split("\s+");
        for (String p : parts) {
            int idx = p.indexOf(':');
            if (idx > 0) map.put(p.substring(0, idx), p.substring(idx + 1));
        }
        ArrayList<Map.Entry<String, String>> list = new ArrayList<>(map.entrySet());
        list.sort(Comparator.comparing(Map.Entry::getValue));
        StringBuilder sb = new StringBuilder();
        for (Map.Entry<String, String> e : list) {
            sb.append(e.getKey()).append(':').append(e.getValue()).append('
');
        }
        if (sb.length() > 0) sb.setLength(sb.length() - 1);
        System.out.print(sb.toString());
    }
}
