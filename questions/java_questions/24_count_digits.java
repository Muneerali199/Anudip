import java.io.*;

public class Q24CountDigits {
    public static void main(String[] args) throws Exception {
        FastInput in = new FastInput();
        if (!in.hasNext()) return;
        long n = in.nextLong();
        if (n == 0) {
            System.out.print(1);
            return;
        }
        n = Math.abs(n);
        int count = 0;
        while (n > 0) {
            count++;
            n /= 10;
        }
        System.out.print(count);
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
        long nextLong() throws IOException { return Long.parseLong(next()); }
    }
}
