import java.io.*;

public class Q99BankTransactionAnalyzer {
    public static void main(String[] args) throws Exception {
        String s = readAll().trim();
        if (s.isEmpty()) return;
        String[] tokens = s.split("\s+");
        double opening = Double.parseDouble(tokens[0]);
        double balance = opening;
        double largestWithdrawal = 0.0;
        int depositCount = 0;
        boolean hasWithdrawal = false;
        for (int i = 1; i < tokens.length; i++) {
            double t = Double.parseDouble(tokens[i]);
            balance += t;
            if (t < 0) {
                if (!hasWithdrawal || t < largestWithdrawal) largestWithdrawal = t;
                hasWithdrawal = true;
            } else if (t > 0) {
                depositCount++;
            }
        }
        System.out.println("balance:" + balance);
        System.out.println("largest_withdrawal:" + (hasWithdrawal ? largestWithdrawal : 0.0));
        System.out.print("deposit_count:" + depositCount);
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
