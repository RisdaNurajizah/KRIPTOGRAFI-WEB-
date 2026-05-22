def prepare_key(key):
    # Mengubah ke uppercase dan mengganti J menjadi I
    key = key.upper().replace('J', 'I')
    clean_key = []
    for char in key:
        if char.isalpha() and char not in clean_key:
            clean_key.append(char)
            
    # Mengisi sisa matriks dengan alfabet lain (tanpa J)
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    for char in alphabet:
        if char not in clean_key:
            clean_key.append(char)
            
    # Mengubah list menjadi matriks 5x5
    matrix = [clean_key[i:i+5] for i in range(0, 25, 5)]
    return matrix

def find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c
    return None

def prepare_text(text, encrypt=True):
    # Bersihkan teks, hanya ambil alfabet, ubah J jadi I, dan jadikan uppercase
    clean_text = "".join([c.upper() for c in text if c.isalpha()]).replace('J', 'I')
    
    if not encrypt:
        return [clean_text[i:i+2] for i in range(0, len(clean_text), 2)]

    prepared_pairs = []
    i = 0
    while i < len(clean_text):
        char1 = clean_text[i]
        # Jika char1 adalah huruf terakhir (ganjil), pasangkan dengan 'X'
        if i + 1 == len(clean_text):
            prepared_pairs.append(char1 + 'X')
            i += 1
        else:
            char2 = clean_text[i+1]
            # Jika ada huruf kembar dalam satu pasang, sisipkan 'X'
            if char1 == char2:
                prepared_pairs.append(char1 + 'X')
                i += 1
            else:
                prepared_pairs.append(char1 + char2)
                i += 2
                
    return prepared_pairs

def playfair_process(text, key, action='encrypt'):
    matrix = prepare_key(key)
    is_encrypt = (action == 'encrypt')
    pairs = prepare_text(text, encrypt=is_encrypt)
    
    # Ambil bentuk matriks satu dimensi (flat) untuk memudahkan pengiriman ke frontend
    flat_matrix = [item for sublist in matrix for item in sublist]
    
    result_text = []
    steps = []
    
    # Nilai pergeseran (Enkripsi: +1 maju, Dekripsi: -1/4 mundur)
    shift = 1 if is_encrypt else -1
    
    for pair in pairs:
        if len(pair) < 2:
            continue
        char1, char2 = pair[0], pair[1]
        r1, c1 = find_position(matrix, char1)
        r2, c2 = find_position(matrix, char2)
        
        # Kondisi 1: Baris yang sama
        if r1 == r2:
            new_c1 = (c1 + shift) % 5
            new_c2 = (c2 + shift) % 5
            res_char1 = matrix[r1][new_c1]
            res_char2 = matrix[r2][new_c2]
            desc = "Baris Sama (Geser " + ("Kanan" if is_encrypt else "Kiri") + ")"
            
        # Kondisi 2: Kolom yang sama
        elif c1 == c2:
            new_r1 = (r1 + shift) % 5
            new_r2 = (r2 + shift) % 5
            res_char1 = matrix[new_r1][c1]
            res_char2 = matrix[new_r2][c2]
            desc = "Kolom Sama (Geser " + ("Bawah" if is_encrypt else "Atas") + ")"
            
        # Kondisi 3: Membentuk Persegi (Beda Baris & Kolom)
        else:
            res_char1 = matrix[r1][c2]
            res_char2 = matrix[r2][c1]
            desc = "Bentuk Persegi (Tukar Kolom)"
            
        res_pair = res_char1 + res_char2
        result_text.append(res_pair)
        
        # Log detail edukasi langkah per pasangan huruf
        steps.append({
            'pair': pair,
            'pos1': f"({r1},{c1})",
            'pos2': f"({r2},{c2})",
            'rule': desc,
            'res_pair': res_pair
        })
        
    return "".join(result_text), steps, flat_matrix