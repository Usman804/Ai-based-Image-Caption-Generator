
from flask import Flask, render_template, request
from PIL import Image
import numpy as np
from utils.caption_generator import generate_caption

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return "No image uploaded"

    file = request.files['image']
    image = Image.open(file.stream)

    caption = generate_caption(image)

    return render_template('result.html', caption=caption)

if __name__ == '__main__':
    app.run(debug=True)
