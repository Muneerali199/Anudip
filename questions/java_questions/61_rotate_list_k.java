import java.io.*;

public class Q61RotateListK {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line1 = br.readLine();
        String line2 = br.readLine();
        if (line1 == null) return;
        String[] items = line1.trim().isEmpty() ? new String[0] : line1.trim().split("\s+");
        int k = 0;
        if (line2 != null && !line2.trim().isEmpty()) k = Integer.parseInt(line2.trim());
        if (items.length == 0) return;
        k = k % items.length;
        StringBuilder sb = new StringBuilder();
        for (int i = items.length - k; i < items.length; i++) {
            if (sb.length() > 0) sb.append(' ');
            sb.append(items[i]);
        }
        for (int i = 0; i < items.length - k; i++) {
            if (sb.length() > 0) sb.append(' ');
            sb.append(items[i]);
        }
        System.out.print(sb.toString());
    }
}
