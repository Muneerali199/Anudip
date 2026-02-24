import java.io.*;
import java.util.*;

public class Q55SecondLargestInList {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        TreeSet<Double> set = new TreeSet<>();
        for (String t : tokens) set.add(Double.parseDouble(t));
        if (set.size() < 2) {
            System.out.print("none");
            return;
        }
        Double max = set.last();
        Double second = set.lower(max);
        System.out.print(second);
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
