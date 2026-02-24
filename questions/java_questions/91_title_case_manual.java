import java.io.*;

public class Q91TitleCaseManual {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] words = s.split("\s+");
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < words.length; i++) {
            String w = words[i];
            String out = w.substring(0, 1).toUpperCase() + w.substring(1).toLowerCase();
            if (i > 0) sb.append(' ');
            sb.append(out);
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
