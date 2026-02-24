import java.io.*;

public class Q69TupleCountOccurrence {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null || line2 == null) return;
        String[] tokens = line1.trim().isEmpty() ? new String[0] : line1.trim().split("\s+");
        String target = line2.trim();
        int count = 0;
        for (String t : tokens) if (t.equals(target)) count++;
        System.out.print(count);
    }
}
