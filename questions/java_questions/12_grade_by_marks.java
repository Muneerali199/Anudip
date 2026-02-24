import java.io.*;

public class Q12GradeByMarks {
    public static void main(String[] args) throws Exception {
        FastInput in = new FastInput();
        if (!in.hasNext()) return;
        double m = in.nextDouble();
        String g;
        if (m >= 90) g = "A+";
        else if (m >= 80) g = "A";
        else if (m >= 70) g = "B";
        else if (m >= 60) g = "C";
        else if (m >= 50) g = "D";
        else g = "F";
        System.out.print(g);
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
