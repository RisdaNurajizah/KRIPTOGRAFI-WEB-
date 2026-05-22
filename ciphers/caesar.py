def caesar_encrypt(plaintext, shift):
    """
    Fungsi enkripsi Caesar Cipher yang mengembalikan hasil ciphertext 
    dan list of dict berupa langkah-langkah detail perhitungannya.
    """
    ciphertext = []
    steps = []
    
    for char in plaintext:
        if char.isalpha():
            # Tentukan nilai basis ASCII (65 untuk 'A', 97 untuk 'a')
            base = ord('A') if char.isupper() else ord('a')
            
            # Hitung indeks huruf (0-25)
            p_idx = ord(char) - base
            
            # Terapkan rumus: (P + K) mod 26
            c_idx = (p_idx + shift) % 26
            new_char = chr(base + c_idx)
            ciphertext.append(new_char)
            
            # Catat langkah detail untuk kebutuhan edukasi di UI
            steps.append({
                'char': char,
                'p_idx': p_idx,
                'formula': f"({p_idx} + {shift}) mod 26",
                'c_idx': c_idx,
                'new_char': new_char
            })
        else:
            # Karakter non-alfabet (spasi/tanda baca) tidak diubah
            ciphertext.append(char)
            steps.append({
                'char': char,
                'p_idx': '-',
                'formula': 'Karakter non-alfabet (Tetap)',
                'c_idx': '-',
                'new_char': char
            })
            
    return "".join(ciphertext), steps


def caesar_decrypt(ciphertext, shift):
    """
    Fungsi dekripsi Caesar Cipher yang mengembalikan hasil plaintext 
    dan list of dict berupa langkah-langkah detail perhitungannya.
    """
    plaintext = []
    steps = []
    
    for char in ciphertext:
        if char.isalpha():
            # Tentukan nilai basis ASCII (65 untuk 'A', 97 untuk 'a')
            base = ord('A') if char.isupper() else ord('a')
            
            # Hitung indeks huruf cipher (0-25)
            c_idx = ord(char) - base
            
            # Terapkan rumus dekripsi: (C - K) mod 26
            p_idx = (c_idx - shift) % 26
            new_char = chr(base + p_idx)
            plaintext.append(new_char)
            
            # Catat langkah detail untuk kebutuhan edukasi di UI
            steps.append({
                'char': char,
                'p_idx': c_idx,
                'formula': f"({c_idx} - {shift}) mod 26",
                'c_idx': p_idx,
                'new_char': new_char
            })
        else:
            # Karakter non-alfabet (spasi/tanda baca) tidak diubah
            plaintext.append(char)
            steps.append({
                'char': char,
                'p_idx': '-',
                'formula': 'Karakter non-alfabet (Tetap)',
                'c_idx': '-',
                'new_char': char
            })
            
    return "".join(plaintext), steps