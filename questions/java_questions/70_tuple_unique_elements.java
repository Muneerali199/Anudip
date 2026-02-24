import java.io.*;
import java.util.*;

public class Q70TupleUniqueElements {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        Set<String> set = new HashSet<>();
        boolean unique = true;
        for (String t : tokens) {
            if (!set.add(t)) { unique = false; break; }
        }
        System.out.print(unique ? "unique" : "not unique");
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
