public class Q40Tables1To10 {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= 10; i++) {
            for (int j = 1; j <= 10; j++) {
                if (j > 1) sb.append(' ');
                sb.append(i * j);
            }
            if (i < 10) sb.append('
');
        }
        System.out.print(sb.toString());
    }
}
