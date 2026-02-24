import java.io.*;
import java.util.*;

public class Q84DictFromTwoLists {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null || line2 == null) return;
        String[] keys = line1.trim().isEmpty() ? new String[0] : line1.trim().split("\s+");
        String[] values = line2.trim().isEmpty() ? new String[0] : line2.trim().split("\s+");
        int n = Math.min(keys.length, values.length);
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            sb.append(keys[i]).append(':').append(values[i]).append('
');
        }
        if (sb.length() > 0) sb.setLength(sb.length() - 1);
        System.out.print(sb.toString());
    }
}
