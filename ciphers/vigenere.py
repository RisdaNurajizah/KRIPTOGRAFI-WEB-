def vigenere_encrypt(plaintext, key):
    ciphertext = []
    steps = []
    key = key.upper()
    key_length = len(key)
    key_idx = 0  # Pointer untuk berjalan di kata kunci
    
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            p_val = ord(char) - base
            
            # Ambil karakter kunci saat ini & hitung nilainya (0-25)
            k_char = key[key_idx % key_length]
            k_val = ord(k_char) - ord('A')
            
            # Rumus enkripsi
            c_val = (p_val + k_val) % 26
            new_char = chr(base + c_val)
            ciphertext.append(new_char)
            
            steps.append({
                'char': char,
                'key_char': k_char,
                'before': p_val,
                'formula': f"({p_val} + {k_val}) mod 26",
                'after': c_val,
                'result_char': new_char
            })
            key_idx += 1  # Hanya maju jika karakter adalah alfabet
        else:
            ciphertext.append(char)
            steps.append({
                'char': char, 'key_char': '-', 'before': '-', 
                'formula': 'Non-Alfabet', 'after': '-', 'result_char': char
            })
            
    return "".join(ciphertext), steps

def vigenere_decrypt(ciphertext, key):
    plaintext = []
    steps = []
    key = key.upper()
    key_length = len(key)
    key_idx = 0
    
    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            c_val = ord(char) - base
            
            k_char = key[key_idx % key_length]
            k_val = ord(k_char) - ord('A')
            
            # Rumus dekripsi
            p_val = (c_val - k_val) % 26
            new_char = chr(base + p_val)
            plaintext.append(new_char)
            
            steps.append({
                'char': char,
                'key_char': k_char,
                'before': c_val,
                'formula': f"({c_val} - {k_val}) mod 26",
                'after': p_val,
                'result_char': new_char
            })
            key_idx += 1
        else:
            plaintext.append(char)
            steps.append({
                'char': char, 'key_char': '-', 'before': '-', 
                'formula': 'Non-Alfabet', 'after': '-', 'result_char': char
            })
            
    return "".join(plaintext), steps