import java.io.*;

public class Q92LongestWord {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] words = s.split("\s+");
        String longest = "";
        for (String w : words) if (w.length() > longest.length()) longest = w;
        System.out.print(longest);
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
