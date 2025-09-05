# Professional Image Generator

This web application uses the Google Gemini API to regenerate a user-uploaded product image to look as if it were taken with a professional camera. The user can select from a few different styles to guide the image generation process.

## Features

- Image upload for processing.
- Style selection (Studio, Outdoor, Minimalist, Dramatic).
- Image generation using the Google Gemini 1.5 Flash model.
- Displays the original and generated images side-by-side.

## Setup and Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Create a virtual environment

It's recommended to use a virtual environment to manage dependencies.

```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

### 3. Install dependencies

Install the required Python packages using pip:

```bash
pip install -r requirements.txt
```

### 4. Set up your Google API Key

This project requires a Google API Key for the Gemini API.

1.  Create a file named `.env` in the root of the project directory.
2.  Add your API key to the `.env` file as follows:

    ```
    GOOGLE_API_KEY="YOUR_GOOGLE_API_KEY"
    ```

    Replace `"YOUR_GOOGLE_API_KEY"` with your actual key.

    *Note: The `.env` file is included in `.gitignore` to prevent accidentally committing your API key.*

## How to Run

Once you have completed the setup steps, you can run the Flask application:

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5001`.

## How to Use

1.  Open your web browser and navigate to `http://127.0.0.1:5001`.
2.  Click "Choose a product image" to upload an image from your computer.
3.  Select a desired style from the dropdown menu.
4.  Click the "Generate Image" button.
5.  After a few moments, the original and professionally-styled images will be displayed.

## Model Information

This application uses the `gemini-1.5-flash` model, which is a powerful and fast multimodal model from Google. It can understand information from both text and images, making it perfect for this kind of image regeneration task.
