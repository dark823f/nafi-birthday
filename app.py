from flask import Flask, render_template, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS to allow media file access

# Sample shayaris (replace with your own)
shayaris = [
 "Teri aankhon ke saamne ye seher kon dekhega tu dariya si hai ye leher kon dekhega tu khoobsurat se bhi jyaada khoobsurat hai tujhe dekhne ke baad tajmahal kon dekhega",
      "Aa teri umer mai likh du chand sitaaro se tere janam din mai manau phoolon sa bahaaron se har ek khubsurit duniya se mai le aaoon sajaau yeh mehfil mai har hassen nazaaron"
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/shayaris')
def get_shayaris():
    return jsonify(shayaris)

if __name__ == '__main__':
    app.run(debug=True, port=5000)