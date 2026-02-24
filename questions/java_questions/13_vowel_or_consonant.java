import java.io.*;

public class Q13VowelOrConsonant {
    public static void main(String[] args) throws Exception {
        FastInput in = new FastInput();
        if (!in.hasNext()) return;
        String s = in.next();
        if (s == null || s.isEmpty()) return;
        char ch = Character.toLowerCase(s.charAt(0));
        if ("aeiou".indexOf(ch) >= 0) System.out.print("vowel");
        else if (Character.isLetter(ch)) System.out.print("consonant");
        else System.out.print("invalid");
    }

    static class FastInput {
        private final byte[] buffer = new byte[1 << 16];
        private int ptr = 0, len = 0;
        private int read() throws IOException {
            if (ptr >= len) {
                len = System.in.read(buffer);
                ptr = 0;
                if (len <= 0) return -1;
            }
            return buffer[ptr++];
        }
        boolean hasNext() throws IOException {
            int c;
            while ((c = read()) != -1) {
                if (!Character.isWhitespace(c)) { ptr--; return true; }
            }
            return false;
        }
        String next() throws IOException {
            StringBuilder sb = new StringBuilder();
            int c;
            while ((c = read()) != -1 && Character.isWhitespace(c)) {}
            if (c == -1) return null;
            do { sb.append((char)c); c = read(); }
            while (c != -1 && !Character.isWhitespace(c));
            return sb.toString();
        }
    }
}
