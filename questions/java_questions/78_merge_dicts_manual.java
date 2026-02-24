import java.io.*;
import java.util.*;

public class Q78MergeDictsManual {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null || line2 == null) return;
        LinkedHashMap<String, String> map = new LinkedHashMap<>();
        parseLineInto(map, line1);
        parseLineInto(map, line2);
        StringBuilder sb = new StringBuilder();
        for (Map.Entry<String, String> e : map.entrySet()) {
            sb.append(e.getKey()).append(':').append(e.getValue()).append('
');
        }
        if (sb.length() > 0) sb.setLength(sb.length() - 1);
        System.out.print(sb.toString());
    }

    static void parseLineInto(Map<String, String> map, String line) {
        String[] parts = line.trim().split("\s+");
        for (String p : parts) {
            int idx = p.indexOf(':');
            if (idx > 0) map.put(p.substring(0, idx), p.substring(idx + 1));
        }
    }
}
