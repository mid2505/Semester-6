import java.math.BigInteger;

public class Affine {
    static int a = 5, b = 8, m = 26;

    static String encrypt(String text) {
        StringBuilder res = new StringBuilder();
        for (char c : text.toUpperCase().toCharArray()) {
            if (Character.isLetter(c)) {
                res.append((char) (((a * (c - 'A') + b) % m) + 'A'));
            } else res.append(c);
        }
        return res.toString();
    }

    static String decrypt(String text) {
        StringBuilder res = new StringBuilder();
        // Use BigInteger to find modular multiplicative inverse of 'a'
        int aInv = BigInteger.valueOf(a).modInverse(BigInteger.valueOf(m)).intValue();
        
        for (char c : text.toUpperCase().toCharArray()) {
            if (Character.isLetter(c)) {
                int val = aInv * (c - 'A' - b);
                // Ensure result is positive before taking modulo
                res.append((char) (((val % m + m) % m) + 'A'));
            } else res.append(c);
        }
        return res.toString();
    }

    public static void main(String[] args) {
        String msg = "HELLO WORLD";
        String cipher = encrypt(msg);
        System.out.println("Encrypted: " + cipher);
        System.out.println("Decrypted: " + decrypt(cipher));
    }
}

