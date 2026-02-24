import java.io.*;
import java.util.*;

public class Q98StudentMarksAnalyzer {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        String line;
        LinkedHashMap<String, Double> marks = new LinkedHashMap<>();
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (line.isEmpty()) continue;
            String[] parts = line.split("\s+");
            if (parts.length < 2) continue;
            String name = parts[0];
            double score = Double.parseDouble(parts[1]);
            if (score >= 0 && score <= 100) marks.put(name, score);
        }
        if (marks.isEmpty()) return;
        double sum = 0;
        String topper = null;
        double best = Double.NEGATIVE_INFINITY;
        for (Map.Entry<String, Double> e : marks.entrySet()) {
            sum += e.getValue();
            if (e.getValue() > best) { best = e.getValue(); topper = e.getKey(); }
        }
        double avg = sum / marks.size();
        System.out.println("average:" + avg);
        System.out.println("topper:" + topper);
        for (Map.Entry<String, Double> e : marks.entrySet()) {
            System.out.println(e.getKey() + ":" + grade(e.getValue()));
        }
    }

    static String grade(double m) {
        if (m >= 90) return "A+";
        if (m >= 80) return "A";
        if (m >= 70) return "B";
        if (m >= 60) return "C";
        if (m >= 50) return "D";
        return "F";
    }
}
