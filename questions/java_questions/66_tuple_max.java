import java.io.*;

public class Q66TupleMax {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        double max = Double.parseDouble(tokens[0]);
        for (int i = 1; i < tokens.length; i++) {
            double v = Double.parseDouble(tokens[i]);
            if (v > max) max = v;
        }
        System.out.print(max);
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
