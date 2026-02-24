import java.io.*;
import java.util.*;

public class Q56FrequencyInList {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        LinkedHashMap<String, Integer> freq = new LinkedHashMap<>();
        for (String t : tokens) freq.put(t, freq.getOrDefault(t, 0) + 1);
        StringBuilder sb = new StringBuilder();
        for (Map.Entry<String, Integer> e : freq.entrySet()) {
            sb.append(e.getKey()).append(' ').append(e.getValue()).append('
');
        }
        if (sb.length() > 0) sb.setLength(sb.length() - 1);
        System.out.print(sb.toString());
    }

    static String readAll() throws IOException {
        StringBuilder sb = new StringBuilder();
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line;
        while ((line = br.readLine()) != null) sb.append(line).append('
');
        return sb.toString();
    }
}
