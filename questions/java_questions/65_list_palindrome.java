import java.io.*;

public class Q65ListPalindrome {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        int i = 0, j = tokens.length - 1;
        boolean ok = true;
        while (i < j) {
            if (!tokens[i].equals(tokens[j])) { ok = false; break; }
            i++; j--;
        }
        System.out.print(ok ? "palindrome" : "not palindrome");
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
