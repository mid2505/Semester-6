import java.util.Scanner;

public class des {

    // --- Permutation Tables ---
    private static final int[] P10 = {3, 5, 2, 7, 4, 10, 1, 9, 8, 6};
    private static final int[] P8  = {6, 3, 7, 4, 8, 5, 10, 9};
    private static final int[] P4  = {2, 4, 3, 1};
    private static final int[] IP  = {2, 6, 3, 1, 4, 8, 5, 7};
    private static final int[] IPI = {4, 1, 3, 5, 7, 2, 8, 6};
    private static final int[] EP  = {4, 1, 2, 3, 2, 3, 4, 1};

    // --- S-Boxes ---
    private static final String[][] S0 = {
        {"01", "00", "11", "10"}, {"11", "10", "01", "00"},
        {"00", "10", "01", "11"}, {"11", "01", "11", "10"}
    };
    private static final String[][] S1 = {
        {"00", "01", "10", "11"}, {"10", "00", "01", "11"},
        {"11", "00", "01", "00"}, {"10", "01", "00", "11"}
    };

    // --- Helper Methods ---
    private static String permute(String input, int[] table) {
        StringBuilder sb = new StringBuilder();
        for (int index : table) {
            sb.append(input.charAt(index - 1));
        }
        return sb.toString();
    }

    private static String leftShift(String bits, int n) {
        return bits.substring(n) + bits.substring(0, n);
    }

    private static String xor(String a, String b) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < a.length(); i++) {
            sb.append(a.charAt(i) == b.charAt(i) ? "0" : "1");
        }
        return sb.toString();
    }

    private static String sbox(String bits, String[][] box) {
        int row = Integer.parseInt("" + bits.charAt(0) + bits.charAt(3), 2);
        int col = Integer.parseInt("" + bits.charAt(1) + bits.charAt(2), 2);
        return box[row][col];
    }

    // --- Core Logic ---
    private static String fk(String bits, String key, int round) {
        String L = bits.substring(0, 4);
        String R = bits.substring(4, 8);
        System.out.println("Round " + round + " - Split: L=" + L + ", R=" + R);

        String epR = permute(R, EP);
        String xored = xor(epR, key);
        
        String s0Out = sbox(xored.substring(0, 4), S0);
        String s1Out = sbox(xored.substring(4, 8), S1);
        
        String p4Out = permute(s0Out + s1Out, P4);
        String resultL = xor(L, p4Out);
        
        System.out.println("Round " + round + " - Output: " + resultL + R);
        return resultL + R;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter 10-bit Key: ");
        String key = sc.nextLine().trim();
        System.out.print("Enter 8-bit Plaintext: ");
        String plain = sc.nextLine().trim();

        // 1. Key Generation
        System.out.println("\n--- KEY GENERATION ---");
        String p10Key = permute(key, P10);
        String L = p10Key.substring(0, 5);
        String R = p10Key.substring(5, 10);
        
        String k1 = permute(leftShift(L, 1) + leftShift(R, 1), P8);
        String k2 = permute(leftShift(leftShift(L, 1), 2) + leftShift(leftShift(R, 1), 2), P8);
        System.out.println("K1: " + k1 + "\nK2: " + k2);

        // 2. Encryption
        System.out.println("\n--- ENCRYPTION ---");
        String state = permute(plain, IP);
        System.out.println("After IP: " + state);

        state = fk(state, k1, 1);
        
        // Swap
        state = state.substring(4, 8) + state.substring(0, 4);
        System.out.println("After Swap: " + state);

        state = fk(state, k2, 2);

        String ciphertext = permute(state, IPI);
        System.out.println("\nFinal Ciphertext: " + ciphertext);
        
        sc.close();
    }
}

