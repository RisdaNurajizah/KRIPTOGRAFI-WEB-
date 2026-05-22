import math

def mod_inverse(a, m=26):
    # Mencari nilai modular multiplicative inverse dari a mod m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def affine_encrypt(plaintext, a, b):
    # Validasi gcd(a, 26) harus sama dengan 1
    if math.gcd(a, 26) != 1:
        return "Error: Nilai kunci 'a' harus relatif prima dengan 26!", None
        
    ciphertext = []
    steps = []
    
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            p_val = ord(char) - base
            
            # Rumus: (a * P + b) mod 26
            c_val = (a * p_val + b) % 26
            new_char = chr(base + c_val)
            ciphertext.append(new_char)
            
            steps.append({
                'char': char,
                'before': p_val,
                'formula': f"({a} * {p_val} + {b}) mod 26",
                'after': c_val,
                'result_char': new_char
            })
        else:
            ciphertext.append(char)
            steps.append({
                'char': char, 'before': '-', 
                'formula': 'Non-Alfabet', 'after': '-', 'result_char': char
            })
            
    return "".join(ciphertext), steps

def affine_decrypt(ciphertext, a, b):
    if math.gcd(a, 26) != 1:
        return "Error: Nilai kunci 'a' harus relatif prima dengan 26!", None
        
    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        return "Error: Modular inverse tidak ditemukan!", None
        
    plaintext = []
    steps = []
    
    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            c_val = ord(char) - base
            
            # Rumus: a_inv * (C - b) mod 26
            p_val = (a_inv * (c_val - b)) % 26
            new_char = chr(base + p_val)
            plaintext.append(new_char)
            
            steps.append({
                'char': char,
                'before': c_val,
                'formula': f"{a_inv} * ({c_val} - {b}) mod 26",
                'after': p_val,
                'result_char': new_char
            })
        else:
            plaintext.append(char)
            steps.append({
                'char': char, 'before': '-', 
                'formula': 'Non-Alfabet', 'after': '-', 'result_char': char
            })
            
    return "".join(plaintext), steps