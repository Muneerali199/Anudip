import java.io.*;

public class Q67TupleMin {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        double min = Double.parseDouble(tokens[0]);
        for (int i = 1; i < tokens.length; i++) {
            double v = Double.parseDouble(tokens[i]);
            if (v < min) min = v;
        }
        System.out.print(min);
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
