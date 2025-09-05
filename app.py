import os
import uuid
from flask import Flask, render_template, request, jsonify, send_from_directory
import google.generativeai as genai
from PIL import Image
from io import BytesIO

# --- Configuration ---
# You must set these environment variables before running the app.
# export GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
# We are not using VertexAI for this example, but the standard Gemini API.
# If you were using Vertex, you would also need:
# export GOOGLE_CLOUD_PROJECT="your-gcp-project"
# export GOOGLE_CLOUD_LOCATION="global"
# export GOOGLE_GENAI_USE_VERTEXAI=True

try:
    # Used for local development.
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass # dotenv is not required for production.

# Configure the Gemini API client
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set.")
genai.configure(api_key=api_key)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['GENERATED_FOLDER'] = os.path.join('static', 'generated')

# Ensure the upload and generated folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['GENERATED_FOLDER'], exist_ok=True)

# --- Style Prompts ---
STYLE_PROMPTS = {
    "studio": "Recreate this product image as if it were taken in a professional photo studio with bright, even lighting. The background should be a clean, solid color. The product should be in sharp focus.",
    "outdoor": "Recreate this product image as if it were taken outdoors during the golden hour. The lighting should be warm and soft, with long shadows. The background should be a natural, slightly blurred outdoor scene.",
    "minimalist": "Recreate this product image in a minimalist style. The product should be the sole focus, placed on a simple, neutral surface. The background should be uncluttered and out of focus. Use a shallow depth of field.",
    "dramatic": "Recreate this product image with dramatic, high-contrast lighting. Use hard light to create strong highlights and deep shadows, emphasizing the product's texture and form. The background should be dark and moody."
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    style = request.form.get('style', 'studio') # Default to 'studio' if not provided
    prompt_text = STYLE_PROMPTS.get(style, STYLE_PROMPTS['studio'])

    try:
        # Open the uploaded image
        img = Image.open(file.stream)

        # The model to use. Using gemini-1.5-flash as it is a powerful multimodal model.
        # The documentation suggested 'gemini-2.5-flash-image-preview' for Vertex AI,
        # but for the standard Gemini API, we use the available models like 'gemini-1.5-flash'.
        model = genai.GenerativeModel('gemini-1.5-flash')

        # Create the prompt
        prompt_parts = [
            prompt_text,
            img,
        ]

        # Generate content
        response = model.generate_content(prompt_parts)

        # The response for gemini-1.5-flash with image output is expected to have the image in the parts.
        generated_image_data = None
        for part in response.parts:
            if part.inline_data:
                generated_image_data = part.inline_data.data
                break

        if not generated_image_data:
            # Sometimes the model might return text explaining why it can't generate an image.
            # We should return this to the user.
            return jsonify({'error': f"Model did not return an image. Response: {response.text}"}), 500


        # Save the generated image
        generated_image = Image.open(BytesIO(generated_image_data))

        # Create a unique filename
        unique_filename = f"{uuid.uuid4().hex}.png"
        generated_image_path = os.path.join(app.config['GENERATED_FOLDER'], unique_filename)
        generated_image.save(generated_image_path)

        # The path needs to be accessible from the web, so we return the URL path
        generated_image_url = f"/{app.config['GENERATED_FOLDER']}/{unique_filename}"

        return jsonify({'generated_image_url': generated_image_url})

    except Exception as e:
        # Log the error for debugging
        print(f"An error occurred: {e}")
        return jsonify({'error': str(e)}), 500

# This route is not strictly necessary if the generated folder is inside 'static',
# but it's good practice to have it in case the folder is moved outside 'static'.
@app.route('/static/generated/<filename>')
def generated_file(filename):
    return send_from_directory(app.config['GENERATED_FOLDER'], filename)


if __name__ == '__main__':
    app.run(debug=True, port=5001)
