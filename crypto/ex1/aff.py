def mod_inverse(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None
def affine_encrypt(text, a, b):
    result = ""
    for ch in text:
        if ch.isupper():
            p = ord(ch) - ord('A')
            c = (a * p + b) % 26
            result += chr(c + ord('A'))
        elif ch.islower():
            p = ord(ch) - ord('a')
            c = (a * p + b) % 26
            result += chr(c + ord('a'))
        else:
            result += ch

    return result
def affine_decrypt(text, a, b):
    result = ""
    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        return "Invalid value of 'a'"
    for ch in text:
        if ch.isupper():
            c = ord(ch) - ord('A')
            p = (a_inv * (c - b)) % 26
            result += chr(p + ord('A'))
        elif ch.islower():
            c = ord(ch) - ord('a')
            p = (a_inv * (c - b)) % 26
            result += chr(p + ord('a'))
        else:
            result += ch
    return result

msg = input("Enter message: ")
a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
encrypted = affine_encrypt(msg, a, b)
decrypted = affine_decrypt(encrypted, a, b)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
