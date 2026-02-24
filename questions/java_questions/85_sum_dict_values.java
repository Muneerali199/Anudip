import java.io.*;

public class Q85SumDictValues {
    public static void main(String[] args) throws Exception {
        String line = new BufferedReader(new InputStreamReader(System.in)).readLine();
        if (line == null || line.trim().isEmpty()) return;
        double sum = 0;
        for (String p : line.trim().split("\s+")) {
            int idx = p.indexOf(':');
            if (idx > 0) sum += Double.parseDouble(p.substring(idx + 1));
        }
        System.out.print(sum);
    }
}
