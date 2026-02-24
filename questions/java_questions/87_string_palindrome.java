import java.io.*;

public class Q87StringPalindrome {
    public static void main(String[] args) throws Exception {
        String s = readAll().replaceAll("\r?\n$", "");
        if (s.isEmpty()) return;
        int i = 0, j = s.length() - 1;
        boolean ok = true;
        while (i < j) {
            if (s.charAt(i) != s.charAt(j)) { ok = false; break; }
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
