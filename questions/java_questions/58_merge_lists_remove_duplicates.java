import java.io.*;
import java.util.*;

public class Q58MergeListsRemoveDuplicates {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null) return;
        String[] a = line1.trim().isEmpty() ? new String[0] : line1.trim().split("\s+");
        String[] b = (line2 == null || line2.trim().isEmpty()) ? new String[0] : line2.trim().split("\s+");
        LinkedHashSet<String> set = new LinkedHashSet<>();
        for (String t : a) set.add(t);
        for (String t : b) set.add(t);
        StringBuilder sb = new StringBuilder();
        for (String t : set) {
            if (sb.length() > 0) sb.append(' ');
            sb.append(t);
        }
        System.out.print(sb.toString());
    }
}
