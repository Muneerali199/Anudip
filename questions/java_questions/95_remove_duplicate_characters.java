import java.io.*;
import java.util.*;

public class Q95RemoveDuplicateCharacters {
    public static void main(String[] args) throws Exception {
        String s = readAll();
        if (s == null || s.isEmpty()) return;
        HashSet<Character> seen = new HashSet<>();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (seen.add(ch)) sb.append(ch);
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
