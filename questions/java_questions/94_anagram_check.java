import java.io.*;
import java.util.*;

public class Q94AnagramCheck {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String a = br.readLine();
        String b = br.readLine();
        if (a == null || b == null) return;
        a = a.replace(" ", "").toLowerCase();
        b = b.replace(" ", "").toLowerCase();
        char[] ca = a.toCharArray();
        char[] cb = b.toCharArray();
        Arrays.sort(ca);
        Arrays.sort(cb);
        System.out.print(Arrays.equals(ca, cb) ? "anagram" : "not anagram");
    }
}
