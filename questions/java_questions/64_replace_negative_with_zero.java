import java.io.*;

public class Q64ReplaceNegativeWithZero {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        StringBuilder sb = new StringBuilder();
        for (String t : tokens) {
            double v = Double.parseDouble(t);
            if (sb.length() > 0) sb.append(' ');
            sb.append(v < 0 ? 0 : v);
        }
        System.out.print(sb.toString());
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
