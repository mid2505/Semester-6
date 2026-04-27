import math

def get_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def get_mod_inverse(e, phi):
    d, old_d = 0, 1
    r, old_r = phi, e
    while r != 0:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_d, d = d, old_d - quotient * d
    return old_d + phi if old_d < 0 else old_d

def rsa_demo():
    print("--- RSA Algorithm Step-by-Step ---")
    
    p = int(input("Enter prime number p: "))
    q = int(input("Enter prime number q: "))
    
    n = p * q
    print(f"\nStep 2: n = p * q = {n}")
    
    phi = (p - 1) * (q - 1)
    # Changed from Greek symbol to 'phi' to avoid Encoding Error
    print(f"Step 3: phi(n) = (p-1)*(q-1) = {phi}")
    
    e = int(input(f"Enter public exponent e (1 < e < {phi} and gcd(e,{phi})=1): "))
    if get_gcd(e, phi) != 1:
        print("Error: e is not coprime to phi(n)!")
        return

    d = get_mod_inverse(e, phi)
    print(f"Step 5: d (modular inverse of e mod phi(n)) = {d}")
    
    print(f"\nPublic Key (n, e): ({n}, {e})")
    print(f"Private Key (n, d): ({n}, {d})")
    
    m = int(input("\nEnter integer message to encrypt: "))
    c = pow(m, e, n)
    print(f"Step 7: Encrypted Ciphertext c = {c}")
    
    decrypted_m = pow(c, d, n)
    print(f"Step 8: Decrypted Message m = {decrypted_m}")

if __name__ == "__main__":
    rsa_demo()

