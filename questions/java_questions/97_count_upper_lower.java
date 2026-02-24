import java.io.*;

public class Q97CountUpperLower {
    public static void main(String[] args) throws Exception {
        String s = readAll();
        if (s == null || s.isEmpty()) return;
        int upper = 0, lower = 0;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (Character.isUpperCase(ch)) upper++;
            else if (Character.isLowerCase(ch)) lower++;
        }
        System.out.print(upper + " " + lower);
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
