public class VigenereCipher {
    static String encrypt(String text, String key, StringBuilder steps) {
        String up = text.toUpperCase();
        String k = key.toUpperCase().replaceAll("[^A-Z]", "");
        if (k.length() == 0) return "";
        StringBuilder result = new StringBuilder();
        steps.append("ENCRYPTION TABLE:\n");
        steps.append("Position | Plaintext | Key | Calculation | Ciphertext\n");
        int keyIndex = 0;
        for (int i = 0; i < up.length(); i++) {
            char ch = up.charAt(i);
            if (ch >= 'A' && ch <= 'Z') {
                int p = ch - 'A';
                char keyChar = k.charAt(keyIndex % k.length());
                int kk = keyChar - 'A';
                int c = (p + kk) % 26;
                char enc = (char)(c + 'A');
                result.append(enc);
                steps.append(String.format("   %2d    |     %c     |  %c  |   %d+%d=%d   |     %c\n", i, ch, keyChar, p, kk, c, enc));
                keyIndex++;
            } else {
                result.append(ch);
            }
        }
        return result.toString();
    }

    static String decrypt(String text, String key, StringBuilder steps) {
        String up = text.toUpperCase();
        String k = key.toUpperCase().replaceAll("[^A-Z]", "");
        if (k.length() == 0) return "";
        StringBuilder result = new StringBuilder();
        steps.append("DECRYPTION TABLE:\n");
        steps.append("Position | Ciphertext | Key | Calculation | Plaintext\n");
        int keyIndex = 0;
        for (int i = 0; i < up.length(); i++) {
            char ch = up.charAt(i);
            if (ch >= 'A' && ch <= 'Z') {
                int c = ch - 'A';
                char keyChar = k.charAt(keyIndex % k.length());
                int kk = keyChar - 'A';
                int p = (c - kk + 26) % 26;
                char dec = (char)(p + 'A');
                result.append(dec);
                steps.append(String.format("   %2d    |      %c     |  %c  |  %d-%d=%d   |     %c\n", i, ch, keyChar, c, kk, p, dec));
                keyIndex++;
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
        System.out.print("Enter keyword: ");
        String key = sc.nextLine();
        if (key == null || key.trim().isEmpty()) { System.out.println("Invalid keyword"); sc.close(); return; }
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
