from flask import Flask, request, render_template
import hashlib

app = Flask(__name__)

# Home route
@app.route('/')
def index():
    return render_template('home.html')

# Upload route (GET for form, POST for processing)
@app.route('/upload', methods=['GET', 'POST'])
def hash_file():
    hash_value = None
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('result.html', hash_value=None)

        file = request.files['file']
        if file and file.filename != '':
            file_data = file.read()
            hash_value = hashlib.sha256(file_data).hexdigest()

    # Agar POST k baad hai toh result dikhao
    if request.method == 'POST':
        return render_template('result.html', hash_value=hash_value)

    # Agar sirf GET hai toh upload page dikhao
    return render_template('upload.html')

if __name__ == '__main__':
    app.run(debug=True)
