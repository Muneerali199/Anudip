import java.io.*;
import java.util.*;

public class Q82SafeRemoveKey {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line = br.readLine();
        String key = br.readLine();
        if (line == null) return;
        LinkedHashMap<String, String> map = new LinkedHashMap<>();
        if (!line.trim().isEmpty()) {
            for (String p : line.trim().split("\s+")) {
                int idx = p.indexOf(':');
                if (idx > 0) map.put(p.substring(0, idx), p.substring(idx + 1));
            }
        }
        if (key != null) map.remove(key.trim());
        StringBuilder sb = new StringBuilder();
        for (Map.Entry<String, String> e : map.entrySet()) {
            sb.append(e.getKey()).append(':').append(e.getValue()).append('
');
        }
        if (sb.length() > 0) sb.setLength(sb.length() - 1);
        System.out.print(sb.toString());
    }
}
