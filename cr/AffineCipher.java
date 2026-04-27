public class AffineCipher {
    static int gcd(int a, int b) {
        while (b != 0) {
            int temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }

    static int modInverse(int a, int m) {
        a = ((a % m) + m) % m;
        for (int x = 1; x < m; x++) {
            if ((a * x) % m == 1) return x;
        }
        return -1;
    }

    static String encrypt(String text, int a, int b, StringBuilder steps) {
        String up = text.toUpperCase();
        StringBuilder result = new StringBuilder();
        steps.append("ENCRYPTION PROCESS:\n");
        steps.append("Formula: E(x) = ("+a+"x + "+b+") mod 26\n\n");
        for (int i = 0; i < up.length(); i++) {
            char ch = up.charAt(i);
            if (ch >= 'A' && ch <= 'Z') {
                int x = ch - 'A';
                int encrypted = (a * x + b) % 26;
                char encChar = (char)(encrypted + 'A');
                result.append(encChar);
                steps.append(ch+"("+x+") → ("+a+"×"+x+" + "+b+") mod 26 = "+encrypted+" → "+encChar+"\n");
            } else {
                result.append(ch);
            }
        }
        return result.toString();
    }

    static String decrypt(String text, int a, int b, StringBuilder steps) {
        String up = text.toUpperCase();
        StringBuilder result = new StringBuilder();
        steps.append("DECRYPTION PROCESS:\n");
        if (gcd(a,26) != 1) {
            steps.append("Error: Key A must be coprime with 26!\n");
            return "";
        }
        int aInv = modInverse(a, 26);
        steps.append("Formula: D(y) = "+aInv+"(y - "+b+") mod 26\n");
        steps.append("Modular inverse of "+a+": "+aInv+"\n\n");
        for (int i = 0; i < up.length(); i++) {
            char ch = up.charAt(i);
            if (ch >= 'A' && ch <= 'Z') {
                int y = ch - 'A';
                int decrypted = (aInv * (y - b + 26)) % 26;
                char decChar = (char)(decrypted + 'A');
                result.append(decChar);
                steps.append(ch+"("+y+") → "+aInv+"×("+y+" - "+b+") mod 26 = "+decrypted+" → "+decChar+"\n");
            } else {
                result.append(ch);
            }
        }
        return result.toString();
    }

    public static void main(String[] args) {
        java.util.Scanner sc = new java.util.Scanner(System.in);
        System.out.print("Enter text: ");
        String sample = sc.nextLine();
        System.out.print("Enter key A (must be coprime with 26): ");
        int a = 0;
        try { a = Integer.parseInt(sc.nextLine().trim()); } catch (Exception e) { System.out.println("Invalid A"); sc.close(); return; }
        System.out.print("Enter key B: ");
        int b = 0;
        try { b = Integer.parseInt(sc.nextLine().trim()); } catch (Exception e) { System.out.println("Invalid B"); sc.close(); return; }
        StringBuilder stepsEnc = new StringBuilder();
        String cipher = encrypt(sample, a, b, stepsEnc);
        System.out.println(cipher);
        System.out.println(stepsEnc.toString());
        StringBuilder stepsDec = new StringBuilder();
        String plain = decrypt(cipher, a, b, stepsDec);
        System.out.println(plain);
        System.out.println(stepsDec.toString());
        sc.close();
    }
}
