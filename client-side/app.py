from flask import Flask, request, jsonify, render_template
from PIL import Image
import requests
import os
from io import BytesIO
import base64

app = Flask(__name__)


@app.route('/')
def home():
    return render_template("index.html")


@app.route("/preds", methods=['POST'])
def submit():
    cloth = request.files['cloth']
    model = request.files['model']

    ## replace the url from the ngrok url provided on the notebook on server.
    backend_url = os.environ.get("BACKEND_URL")
    if not backend_url:
         return "Error: BACKEND_URL environment variable not set. Please set it to the Ngrok URL from Colab.", 500

    url = f"{backend_url.rstrip('/')}/api/transform"
    print(f"sending to {url}")
    try:
        response = requests.post(url=url, files={"cloth":cloth.stream, "model":model.stream})
        response.raise_for_status() # Check for HTTP errors
    except requests.exceptions.RequestException as e:
         return f"Error connecting to backend: {e}", 500

    op = Image.open(BytesIO(response.content))

    buffer = BytesIO()
    op.save(buffer, 'png')
    buffer.seek(0)

    data = buffer.read()
    data = base64.b64encode(data).decode()


    return render_template('index.html', op=data)
    # return render_template('index.html', test=True)

if __name__ == '__main__':
    app.run(debug=True)
