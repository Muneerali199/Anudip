import java.io.*;
import java.util.*;

public class Q72SetIntersection {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null || line2 == null) return;
        Set<String> a = new HashSet<>();
        if (!line1.trim().isEmpty()) for (String t : line1.trim().split("\s+")) a.add(t);
        Set<String> b = new HashSet<>();
        if (!line2.trim().isEmpty()) for (String t : line2.trim().split("\s+")) b.add(t);
        a.retainAll(b);
        ArrayList<String> list = new ArrayList<>(a);
        Collections.sort(list);
        System.out.print(String.join(" ", list));
    }
}
