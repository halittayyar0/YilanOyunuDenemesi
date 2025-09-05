document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('upload-form');
    const loadingDiv = document.getElementById('loading');
    const resultDiv = document.getElementById('result');
    const errorDiv = document.getElementById('error');
    const originalImage = document.getElementById('original-image');
    const generatedImage = document.getElementById('generated-image');
    const fileInput = document.getElementById('file');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        if (!fileInput.files || fileInput.files.length === 0) {
            showError('Please select an image file.');
            return;
        }

        // Show loading and hide previous results
        loadingDiv.classList.remove('hidden');
        resultDiv.classList.add('hidden');
        errorDiv.classList.add('hidden');

        // Display original image
        const file = fileInput.files[0];
        originalImage.src = URL.createObjectURL(file);

        const formData = new FormData(form);

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                body: formData,
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'An unknown error occurred.');
            }

            if (data.generated_image_url) {
                generatedImage.src = data.generated_image_url;
                // Wait for the image to load before showing the result
                generatedImage.onload = () => {
                    resultDiv.classList.remove('hidden');
                };
            } else {
                // This case should be handled by the error block, but as a fallback
                showError('Backend did not return an image URL.');
            }


        } catch (err) {
            showError(err.message);
        } finally {
            loadingDiv.classList.add('hidden');
        }
    });

    function showError(message) {
        errorDiv.textContent = message;
        errorDiv.classList.remove('hidden');
    }
});
