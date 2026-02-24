import java.io.*;
import java.util.*;

public class Q76TopperInDict {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line;
        String topper = null;
        double best = Double.NEGATIVE_INFINITY;
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (line.isEmpty()) continue;
            String[] parts = line.split("\s+");
            if (parts.length < 2) continue;
            String name = parts[0];
            double score = Double.parseDouble(parts[1]);
            if (score > best) { best = score; topper = name; }
        }
        if (topper != null) System.out.print(topper);
    }
}
