from flask import Flask, render_template, request

# Import fungsi modul kriptografi dari folder ciphers secara modular
from ciphers.caesar import caesar_encrypt, caesar_decrypt
from ciphers.vigenere import vigenere_encrypt, vigenere_decrypt
from ciphers.affine import affine_encrypt, affine_decrypt
from ciphers.hill import hill_encrypt, hill_decrypt
from ciphers.playfair import playfair_process

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Inisialisasi variabel default agar template tidak error saat pertama kali dimuat (GET)
    result = None
    steps = None
    text = ""
    cipher_type = "caesar"
    action = "encrypt"
    
    # Nilai default untuk form input masing-masing cipher (Sticky Form)
    shift = 1
    vigenere_key = ""
    affine_a = 3
    affine_b = 5
    hill_a, hill_b, hill_c, hill_d = 3, 3, 2, 5  # Matriks default aman untuk Hill
    playfair_key = ""
    playfair_matrix = None  # Menyimpan bentuk flat list matriks 5x5 Playfair
    
    if request.method == 'POST':
        # Mengambil input umum dari form
        text = request.form.get('text', '')
        cipher_type = request.form.get('cipher_type', 'caesar')
        action = request.form.get('action', 'encrypt')
        
        # 1. LOGIKA CAESAR CIPHER
        if cipher_type == "caesar":
            shift = int(request.form.get('shift', 1))
            if action == 'encrypt':
                result, steps = caesar_encrypt(text, shift)
            else:
                result, steps = caesar_decrypt(text, shift)
                
        # 2. LOGIKA VIGENERE CIPHER
        elif cipher_type == "vigenere":
            vigenere_key = request.form.get('vigenere_key', '').strip()
            if vigenere_key.isalpha():
                if action == 'encrypt':
                    result, steps = vigenere_encrypt(text, vigenere_key)
                else:
                    result, steps = vigenere_decrypt(text, vigenere_key)
            else:
                result = "Error: Kunci Vigenère harus berupa karakter alfabet saja!"
                
        # 3. LOGIKA AFFINE CIPHER
        elif cipher_type == "affine":
            affine_a = int(request.form.get('affine_a', 3))
            affine_b = int(request.form.get('affine_b', 5))
            if action == 'encrypt':
                result, steps = affine_encrypt(text, affine_a, affine_b)
            else:
                result, steps = affine_decrypt(text, affine_a, affine_b)
                
        # 4. LOGIKA HILL CIPHER
        elif cipher_type == "hill":
            hill_a = int(request.form.get('hill_a', 3))
            hill_b = int(request.form.get('hill_b', 3))
            hill_c = int(request.form.get('hill_c', 2))
            hill_d = int(request.form.get('hill_d', 5))
            
            matrix = [hill_a, hill_b, hill_c, hill_d]
            if action == 'encrypt':
                result, steps = hill_encrypt(text, matrix)
            else:
                result, steps = hill_decrypt(text, matrix)
                
        # 5. LOGIKA PLAYFAIR CIPHER
        elif cipher_type == "playfair":
            playfair_key = request.form.get('playfair_key', '').strip()
            if playfair_key.isalpha():
                res, stp, mtx = playfair_process(text, playfair_key, action)
                result = res
                steps = stp
                playfair_matrix = mtx
            else:
                result = "Error: Kunci Playfair harus berupa karakter alfabet saja!"
                
    # Melempar semua status data kembali ke frontend HTML
    return render_template(
        'index.html', 
        result=result, 
        steps=steps, 
        text=text, 
        cipher_type=cipher_type, 
        action=action, 
        shift=shift, 
        vigenere_key=vigenere_key, 
        affine_a=affine_a, 
        affine_b=affine_b,
        hill_a=hill_a, 
        hill_b=hill_b, 
        hill_c=hill_c, 
        hill_d=hill_d,
        playfair_key=playfair_key,
        playfair_matrix=playfair_matrix
    )

if __name__ == '__main__':
    # Mengaktifkan mode debug agar server auto-restart saat kode diubah
    app.run(debug=True)