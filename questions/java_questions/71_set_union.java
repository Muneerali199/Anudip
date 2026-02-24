import java.io.*;
import java.util.*;

public class Q71SetUnion {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null || line2 == null) return;
        Set<String> set = new HashSet<>();
        if (!line1.trim().isEmpty()) for (String t : line1.trim().split("\s+")) set.add(t);
        if (!line2.trim().isEmpty()) for (String t : line2.trim().split("\s+")) set.add(t);
        ArrayList<String> list = new ArrayList<>(set);
        Collections.sort(list);
        System.out.print(String.join(" ", list));
    }
}
