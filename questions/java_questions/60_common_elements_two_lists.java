import java.io.*;
import java.util.*;

public class Q60CommonElementsTwoLists {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null) return;
        Set<String> a = new HashSet<>();
        if (!line1.trim().isEmpty()) for (String t : line1.trim().split("\s+")) a.add(t);
        Set<String> b = new HashSet<>();
        if (line2 != null && !line2.trim().isEmpty()) for (String t : line2.trim().split("\s+")) b.add(t);
        a.retainAll(b);
        StringBuilder sb = new StringBuilder();
        ArrayList<String> list = new ArrayList<>(a);
        Collections.sort(list);
        for (String t : list) {
            if (sb.length() > 0) sb.append(' ');
            sb.append(t);
        }
        System.out.print(sb.toString());
    }
}
