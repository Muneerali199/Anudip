import java.io.*;

public class Q59SeparateEvenOdd {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        StringBuilder evens = new StringBuilder();
        StringBuilder odds = new StringBuilder();
        for (String t : tokens) {
            int v = Integer.parseInt(t);
            if (v % 2 == 0) {
                if (evens.length() > 0) evens.append(' ');
                evens.append(v);
            } else {
                if (odds.length() > 0) odds.append(' ');
                odds.append(v);
            }
        }
        System.out.println(evens.toString());
        System.out.print(odds.toString());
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
