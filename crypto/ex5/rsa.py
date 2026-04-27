import math

def get_gcd(a, b):
    """Compute the greatest common divisor using Euclid's Algorithm."""
    while b:
        a, b = b, a % b
    return a

def get_mod_inverse(e, phi):
    """Compute the modular multiplicative inverse using the Extended Euclidean Algorithm."""
    d, old_d = 0, 1
    r, old_r = phi, e
    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_d, d = d, old_d - quotient * d
    return old_d + phi if old_d < 0 else old_d

def rsa_demo():
    print("--- RSA Algorithm Step-by-Step ---")
    
    # Step 1: Input primes
    p = int(input("Enter prime number p: "))
    q = int(input("Enter prime number q: "))
    
    # Step 2: Compute n
    n = p * q
    print(f"\nStep 2: n = p * q = {n}")
    
    # Step 3: Compute Euler's Totient phi(n)
    phi = (p - 1) * (q - 1)
    print(f"Step 3: φ(n) = (p-1)*(q-1) = {phi}")
    
    # Step 4: Choose public exponent e
    e = int(input(f"Enter public exponent e (1 < e < {phi} and coprime to {phi}): "))
    if get_gcd(e, phi) != 1:
        print("Error: e is not coprime to φ(n)!")
        return

    # Step 5: Compute private key d
    d = get_mod_inverse(e, phi)
    print(f"Step 5: d (modular inverse of e mod φ(n)) = {d}")
    
    # Step 6: Keys
    print(f"\nPublic Key (n, e): ({n}, {e})")
    print(f"Private Key (n, d): ({n}, {d})")
    
    # Step 7: Encryption
    m = int(input("\nEnter integer message to encrypt: "))
    c = pow(m, e, n)  # Efficient modular exponentiation: (m^e) % n
    print(f"Step 7: Encrypted Ciphertext c = {c}")
    
    # Step 8: Decryption
    decrypted_m = pow(c, d, n)  # Efficient modular exponentiation: (c^d) % n
    print(f"Step 8: Decrypted Message m = {decrypted_m}")

if __name__ == "__main__":
    rsa_demo()

