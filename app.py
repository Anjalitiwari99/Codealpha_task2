from flask import Flask, render_template, request, send_file
import os
from extractor import extract_emails

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
RESULTS_FOLDER = 'results'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file part", 400
    
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    
    if file:
        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(input_path)
        
        with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
        emails = extract_emails(content)
        count = len(emails)
        
        output_filename = f"cleaned_{file.filename}"
        output_path = os.path.join(RESULTS_FOLDER, output_filename)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            for email in emails:
                f.write(email + '\n')
                
        return render_template('index.html', count=count, output_file=output_filename, emails=emails[:10])

@app.route('/download/<filename>')
def download_file(filename):
    return send_file(os.path.join(RESULTS_FOLDER, filename), as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
