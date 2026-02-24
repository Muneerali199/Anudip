import java.io.*;
import java.util.*;

public class Q81KeyWithMaxValue {
    public static void main(String[] args) throws Exception {
        String line = new BufferedReader(new InputStreamReader(System.in)).readLine();
        if (line == null || line.trim().isEmpty()) return;
        String[] parts = line.trim().split("\s+");
        String bestKey = null;
        double bestVal = Double.NEGATIVE_INFINITY;
        for (String p : parts) {
            int idx = p.indexOf(':');
            if (idx > 0) {
                String k = p.substring(0, idx);
                double v = Double.parseDouble(p.substring(idx + 1));
                if (v > bestVal) { bestVal = v; bestKey = k; }
            }
        }
        if (bestKey != null) System.out.print(bestKey);
    }
}
