import java.io.*;

public class Q17TriangleType {
    public static void main(String[] args) throws Exception {
        FastInput in = new FastInput();
        if (!in.hasNext()) return;
        double a = in.nextDouble();
        if (!in.hasNext()) return;
        double b = in.nextDouble();
        if (!in.hasNext()) return;
        double c = in.nextDouble();
        if (a + b <= c || a + c <= b || b + c <= a) {
            System.out.print("not_triangle");
        } else if (a == b && b == c) {
            System.out.print("equilateral");
        } else if (a == b || b == c || a == c) {
            System.out.print("isosceles");
        } else {
            System.out.print("scalene");
        }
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
        double nextDouble() throws IOException { return Double.parseDouble(next()); }
    }
}
