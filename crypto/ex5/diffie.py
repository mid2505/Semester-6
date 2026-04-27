def is_prime(n):
    """Check if a number is prime."""
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def run_diffie_hellman():
    print("--- Diffie-Hellman Key Exchange ---")

    # Step 1: Public Parameters
    p = int(input("Enter prime number (p): "))
    if not is_prime(p):
        print("Error: p must be a prime number.")
        return
        
    g = int(input("Enter primitive root (g): "))
    
    # Step 2 & 3: Private Keys
    a = int(input("Alice's secret key (a): "))
    b = int(input("Bob's secret key (b): "))

    print(f"\nStep 1: Public parameters are p = {p}, g = {g}")
    print(f"Step 2: Alice chooses secret key a = {a}")
    print(f"Step 3: Bob chooses secret key b = {b}")

    # Step 4: Alice computes A = g^a mod p
    A = pow(g, a, p)
    print(f"\nStep 4: Alice computes public value A = g^a mod p")
    print(f"       A = {g}^{a} mod {p} = {A}")

    # Step 5: Bob computes B = g^b mod p
    B = pow(g, b, p)
    print(f"Step 5: Bob computes public value B = g^b mod p")
    print(f"       B = {g}^{b} mod {p} = {B}")

    print("\nStep 6: Alice and Bob exchange public values A and B.")

    # Step 7A: Alice computes shared secret S = B^a mod p
    s_alice = pow(B, a, p)
    print(f"\nStep 7A: Alice computes shared secret S = B^a mod p")
    print(f"        S = {B}^{a} mod {p} = {s_alice}")

    # Step 7B: Bob computes shared secret S = A^b mod p
    s_bob = pow(A, b, p)
    print(f"Step 7B: Bob computes shared secret S = A^b mod p")
    print(f"        S = {A}^{b} mod {p} = {s_bob}")

    # Step 8: Conclusion
    if s_alice == s_bob:
        print(f"\nStep 8: Success! Both parties shared secret: {s_alice}")
    else:
        print("\nStep 8: Error! Shared secrets do not match.")

if __name__ == "__main__":
    run_diffie_hellman()

