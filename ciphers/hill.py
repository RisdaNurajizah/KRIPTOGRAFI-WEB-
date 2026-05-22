import math

def mod_inverse(target, m=26):
    target = target % m
    for x in range(1, m):
        if (target * x) % m == 1:
            return x
    return None

def hill_encrypt(plaintext, key_matrix):
    # Menyaring hanya huruf alfabet dan mengubah ke uppercase
    clean_text = "".join([c.upper() for c in plaintext if c.isalpha()])
    
    # Jika ganjil, tambahkan padding 'X'
    if len(clean_text) % 2 != 1:
        pass # panjang genap, aman
    if len(clean_text) % 2 != 0:
        clean_text += 'X'
        
    a, b, c, d = key_matrix
    det = (a * d - b * c) % 26
    
    if math.gcd(det, 26) != 1:
        return "Error: Kunci tidak valid! Determinan matriks wajib relatif prima dengan 26 agar bisa didekripsi.", None

    ciphertext = []
    steps = []
    
    # Proses per 2 karakter
    for i in range(0, len(clean_text), 2):
        char1, char2 = clean_text[i], clean_text[i+1]
        p1, p2 = ord(char1) - 65, ord(char2) - 65
        
        # Perkalian matriks: [a b / c d] * [p1 / p2]
        c1 = (a * p1 + b * p2) % 26
        c2 = (c * p1 + d * p2) % 26
        
        res_char1 = chr(c1 + 65)
        res_char2 = chr(c2 + 65)
        
        ciphertext.append(res_char1)
        ciphertext.append(res_char2)
        
        # Log langkah detail perkalian matriks untuk frontend
        steps.append({
            'pair': f"{char1}{char2}",
            'vector': f"[{p1}, {p2}]",
            'formula_1': f"({a}*{p1} + {b}*{p2}) mod 26",
            'formula_2': f"({c}*{p1} + {d}*{p2}) mod 26",
            'res_idx': f"[{c1}, {c2}]",
            'res_char': f"{res_char1}{res_char2}"
        })
        
    return "".join(ciphertext), steps

def hill_decrypt(ciphertext, key_matrix):
    clean_text = "".join([c.upper() for c in ciphertext if c.isalpha()])
    if len(clean_text) % 2 != 0:
        return "Error: Panjang ciphertext untuk Hill Cipher harus genap!", None
        
    a, b, c, d = key_matrix
    det = (a * d - b * c) % 26
    
    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        return "Error: Matriks kunci tidak memiliki modular inverse (tidak bisa didekripsi)!", None
        
    # Mencari Adjugate Matriks & di-modulo 26
    # [ d  -b ]
    # [ -c  a ]
    inv_a = (d * det_inv) % 26
    inv_b = (-b * det_inv) % 26
    inv_c = (-c * det_inv) % 26
    inv_d = (a * det_inv) % 26
    
    plaintext = []
    steps = []
    
    for i in range(0, len(clean_text), 2):
        char1, char2 = clean_text[i], clean_text[i+1]
        c1, c2 = ord(char1) - 65, ord(char2) - 65
        
        # Perkalian dengan matriks invers
        p1 = (inv_a * c1 + inv_b * c2) % 26
        p2 = (inv_c * c1 + inv_d * c2) % 26
        
        res_char1 = chr(p1 + 65)
        res_char2 = chr(p2 + 65)
        
        plaintext.append(res_char1)
        plaintext.append(res_char2)
        
        steps.append({
            'pair': f"{char1}{char2}",
            'vector': f"[{c1}, {c2}]",
            'formula_1': f"({inv_a}*{c1} + {inv_b}*{c2}) mod 26",
            'formula_2': f"({inv_c}*{c1} + {inv_d}*{c2}) mod 26",
            'res_idx': f"[{p1}, {p2}]",
            'res_char': f"{res_char1}{res_char2}"
        })
        
    return "".join(plaintext), steps