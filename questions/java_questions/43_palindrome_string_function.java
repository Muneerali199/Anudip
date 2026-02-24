import java.io.*;

public class Q43PalindromeStringFunction {
    public static void main(String[] args) throws Exception {
        String s = readAll().replaceAll("\r?\n$", "");
        if (s.isEmpty()) return;
        System.out.print(isPalindrome(s) ? "palindrome" : "not palindrome");
    }

    static boolean isPalindrome(String s) {
        int i = 0, j = s.length() - 1;
        while (i < j) {
            if (s.charAt(i) != s.charAt(j)) return false;
            i++; j--;
        }
        return true;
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
