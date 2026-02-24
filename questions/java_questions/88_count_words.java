import java.io.*;

public class Q88CountWords {
    public static void main(String[] args) throws Exception {
        String s = readAll();
        if (s == null || s.trim().isEmpty()) return;
        String[] words = s.trim().split("\s+");
        System.out.print(words.length);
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
