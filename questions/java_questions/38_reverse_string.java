import java.io.*;

public class Q38ReverseString {
    public static void main(String[] args) throws Exception {
        String s = readAll().replaceAll("\r?\n$", "");
        if (s.isEmpty()) return;
        StringBuilder sb = new StringBuilder(s).reverse();
        System.out.print(sb.toString());
    }

    static String readAll() throws IOException {
        StringBuilder sb = new StringBuilder();
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line;
        while ((line = br.readLine()) != null) {
            sb.append(line).append('
');
        }
        return sb.toString();
    }
}
