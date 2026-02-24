import java.io.*;

public class Q62SumListElements {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        double sum = 0;
        for (String t : tokens) sum += Double.parseDouble(t);
        if (sum == Math.rint(sum)) System.out.print((long) sum);
        else System.out.print(sum);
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
