from flask import Flask, render_template, request
from ciphers.caesar import caesar_encrypt, caesar_decrypt

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    steps = None
    text = ""
    shift = 1
    action = "encrypt"
    
    if request.method == 'POST':
        text = request.form.get('text', '')
        shift = int(request.form.get('shift', 1))
        action = request.form.get('action', 'encrypt')
        
        if action == 'encrypt':
            result, steps = caesar_encrypt(text, shift)
        else:
            result, steps = caesar_decrypt(text, shift)
            
    return render_template('index.html', result=result, steps=steps, text=text, shift=shift, action=action)

if __name__ == '__main__':
    app.run(debug=True)