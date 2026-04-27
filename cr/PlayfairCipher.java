import java.util.*;
public class PlayfairCipher {
    static char[][] generateMatrix(String key) {
        String k = key.toUpperCase().replaceAll("[^A-Z]", "").replace('J', 'I');
        List<Character> matrix = new ArrayList<>();
        boolean[] used = new boolean[26];
        for (char c : k.toCharArray()) {
            if (!used[c - 'A']) {
                used[c - 'A'] = true;
                matrix.add(c);
            }
        }
        for (char c = 'A'; c <= 'Z'; c++) {
            if (c == 'J') continue;
            if (!used[c - 'A']) {
                used[c - 'A'] = true;
                matrix.add(c);
            }
        }
        char[][] m = new char[5][5];
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) {
                m[i][j] = matrix.get(i * 5 + j);
            }
        }
        return m;
    }

    static void printMatrix(char[][] m) {
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) {
                System.out.print(m[i][j]);
                if (j < 4) System.out.print(' ');
            }
            System.out.println();
        }
    }

    static int[] findPos(char[][] m, char ch) {
        for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) if (m[i][j] == ch) return new int[]{i,j};
        return new int[]{-1,-1};
    }

    static String prepareText(String text) {
        String t = text.toUpperCase().replaceAll("[^A-Z]", "").replace('J', 'I');
        StringBuilder prepared = new StringBuilder();
        for (int i = 0; i < t.length(); i++) {
            prepared.append(t.charAt(i));
            if (i < t.length() - 1 && t.charAt(i) == t.charAt(i+1)) prepared.append('X');
        }
        if (prepared.length() % 2 != 0) prepared.append('X');
        return prepared.toString();
    }

    static String encrypt(String text, String key, StringBuilder steps) {
        char[][] m = generateMatrix(key);
        steps.append("MATRIX:\n");
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) steps.append(m[i][j] + (j<4?" ":"\n"));
        }
        String prepared = prepareText(text);
        steps.append("\nDIGRAPH ENCRYPTION:\n");
        steps.append("Prepared text: "+prepared+"\n\n");
        steps.append("Digraph | Position 1 | Position 2 | Rule | Result\n");
        StringBuilder result = new StringBuilder();
        for (int i = 0; i < prepared.length(); i += 2) {
            char a = prepared.charAt(i);
            char b = prepared.charAt(i+1);
            int[] p1 = findPos(m,a);
            int[] p2 = findPos(m,b);
            char enc1, enc2;
            String rule;
            if (p1[0] == p2[0]) {
                enc1 = m[p1[0]][(p1[1]+1)%5];
                enc2 = m[p2[0]][(p2[1]+1)%5];
                rule = "Same row";
            } else if (p1[1] == p2[1]) {
                enc1 = m[(p1[0]+1)%5][p1[1]];
                enc2 = m[(p2[0]+1)%5][p2[1]];
                rule = "Same col";
            } else {
                enc1 = m[p1[0]][p2[1]];
                enc2 = m[p2[0]][p1[1]];
                rule = "Rectangle";
            }
            result.append(enc1).append(enc2);
            steps.append("  "+a+""+b+"    | ("+p1[0]+","+p1[1]+")    | ("+p2[0]+","+p2[1]+")    | "+rule+" | "+enc1+""+enc2+"\n");
        }
        return result.toString();
    }

    static String decrypt(String text, String key, StringBuilder steps) {
        char[][] m = generateMatrix(key);
        steps.append("MATRIX:\n");
        for (int i = 0; i < 5; i++) {
            for (int j = 0; j < 5; j++) steps.append(m[i][j] + (j<4?" ":"\n"));
        }
        String clean = text.toUpperCase().replaceAll("[^A-Z]", "").replace('J','I');
        steps.append("\nDIGRAPH DECRYPTION:\n");
        steps.append("Cipher text: "+clean+"\n\n");
        steps.append("Digraph | Position 1 | Position 2 | Rule | Result\n");
        StringBuilder result = new StringBuilder();
        for (int i = 0; i < clean.length(); i += 2) {
            if (i+1 >= clean.length()) break;
            char a = clean.charAt(i);
            char b = clean.charAt(i+1);
            int[] p1 = findPos(m,a);
            int[] p2 = findPos(m,b);
            char dec1, dec2;
            String rule;
            if (p1[0] == p2[0]) {
                dec1 = m[p1[0]][(p1[1]-1+5)%5];
                dec2 = m[p2[0]][(p2[1]-1+5)%5];
                rule = "Same row";
            } else if (p1[1] == p2[1]) {
                dec1 = m[(p1[0]-1+5)%5][p1[1]];
                dec2 = m[(p2[0]-1+5)%5][p2[1]];
                rule = "Same col";
            } else {
                dec1 = m[p1[0]][p2[1]];
                dec2 = m[p2[0]][p1[1]];
                rule = "Rectangle";
            }
            result.append(dec1).append(dec2);
            steps.append("  "+a+""+b+"    | ("+p1[0]+","+p1[1]+")    | ("+p2[0]+","+p2[1]+")    | "+rule+" | "+dec1+""+dec2+"\n");
        }
        return result.toString();
    }

    public static void main(String[] args) {
        java.util.Scanner sc = new java.util.Scanner(System.in);
        System.out.print("Enter text: ");
        String sample = sc.nextLine();
        System.out.print("Enter keyword: ");
        String key = sc.nextLine();
        if (key == null || key.trim().isEmpty() || sample == null || sample.trim().isEmpty()) { System.out.println("Enter both text and keyword"); sc.close(); return; }
        StringBuilder se = new StringBuilder();
        String cipher = encrypt(sample, key, se);
        System.out.println(cipher);
        System.out.println(se.toString());
        StringBuilder sd = new StringBuilder();
        String plain = decrypt(cipher, key, sd);
        System.out.println(plain);
        System.out.println(sd.toString());
        sc.close();
    }
}
