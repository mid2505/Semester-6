mport java.math.BigInteger;
import java.util.Scanner;

public class RSADemo {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("--- RSA Algorithm Step-by-Step ---");
        
        // Input values
        System.out.print("Enter prime p: ");
        BigInteger p = sc.nextBigInteger();
        
        System.out.print("Enter prime q: ");
        BigInteger q = sc.nextBigInteger();
        
        System.out.print("Enter public exponent e: ");
        BigInteger e = sc.nextBigInteger();
        
        System.out.print("Enter message m (integer): ");
        BigInteger m = sc.nextBigInteger();

        // Step 1: Validation
        if (!p.isProbablePrime(10) || !q.isProbablePrime(10)) {
            System.err.println("Error: p and q must be prime numbers.");
            return;
        }
        if (p.equals(q)) {
            System.err.println("Error: p and q must be distinct.");
            return;
        }

        // Step 2: Compute n
        BigInteger n = p.multiply(q);
        System.out.println("\nStep 2: Compute n = p * q");
        System.out.println("n = " + p + " * " + q + " = " + n);

        // Step 3: Compute phi(n)
        BigInteger phi = p.subtract(BigInteger.ONE).multiply(q.subtract(BigInteger.ONE));
        System.out.println("\nStep 3: Compute phi(n) = (p-1)*(q-1)");
        System.out.println("phi = " + phi);

        // Step 4: Verify e
        System.out.println("\nStep 4: Verify e is coprime with phi(n)");
        if (!e.gcd(phi).equals(BigInteger.ONE)) {
            System.err.println("Error: gcd(e, phi) must be 1. Current gcd: " + e.gcd(phi));
            return;
        }
        System.out.println("gcd(" + e + ", " + phi + ") = 1 (Validated)");

        // Step 5: Compute d (Modular Inverse)
        BigInteger d = e.modInverse(phi);
        System.out.println("\nStep 5: Compute d (modular inverse of e mod phi)");
        System.out.println("d = " + d);

        // Step 6: Keys
        System.out.println("\nStep 6: Keys");
        System.out.println("Public Key (n, e): (" + n + ", " + e + ")");
        System.out.println("Private Key (n, d): (" + n + ", " + d + ")");

        // Step 7: Encryption
        BigInteger c = m.modPow(e, n);
        System.out.println("\nStep 7: Encrypt message");
        System.out.println("c = m^e mod n = " + m + "^" + e + " mod " + n + " = " + c);

        // Step 8: Decryption
        BigInteger decryptedM = c.modPow(d, n);
        System.out.println("\nStep 8: Decrypt ciphertext");
        System.out.println("m = c^d mod n = " + c + "^" + d + " mod " + n + " = " + decryptedM);
        
        sc.close();
    }
}

