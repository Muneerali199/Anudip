import java.io.*;
import java.util.*;

public class Q83CheckKeyExists {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line = br.readLine();
        String key = br.readLine();
        if (line == null || key == null) return;
        HashSet<String> keys = new HashSet<>();
        if (!line.trim().isEmpty()) {
            for (String p : line.trim().split("\s+")) {
                int idx = p.indexOf(':');
                if (idx > 0) keys.add(p.substring(0, idx));
            }
        }
        System.out.print(keys.contains(key.trim()) ? "yes" : "no");
    }
}
