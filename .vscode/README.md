Smart Image Compressor Documentation
1. Overview & Features
What can this tool do?
This application is a lightweight, web-based image optimization tool designed to reduce file sizes significantly without ruining visual quality. It processes images entirely in memory (RAM), meaning uploaded files are processed and sent back immediately without clogging up your server storage.
Key Capabilities:
Multi-Format Conversion:
WebP: The default modern standard. Uses advanced compression algorithms (Method 6) for the best size-to-quality ratio.
JPEG: Optimized for photographs with standard quality control.
PNG: Smart Lossy Compression. If you set Quality < 90%, it intelligently reduces the color palette (Quantization) to 8-bit to slash file sizes while keeping transparency. If Quality ≥ 90%, it remains Lossless.
Batch Processing: Upload 1 or 50 images at once. The tool handles them in a queue.
Live Preview: See the compressed image immediately alongside the original.
Stats Calculation: Instantly see the file size reduction (e.g., "Original: 5MB" → "New: 800KB" | "Savings: 84%").
Privacy-Focused: Images are processed in RAM (io.BytesIO) and are never permanently saved to the hard drive.
Bulk Download: Download individual images or grab everything as a single ZIP file (generated instantly in the browser).

------------------------------------------------------------------------------------------------------

2. Project Structure
For the Flask application to run correctly, your folder structure must look like this:

/my-compression-app
│
├── app.py                 # The main Python backend logic
├── templates/             # REQUIRED FOLDER
│   └── index.html         # The Frontend HTML/CSS/JS interface
│
└── requirements.txt       # (Optional) List of dependencies

-------------------------------------------------------------------------------------------------------

3. Installation & Setup Guide
Prerequisites
Python 3.7+ installed on your system.
Step 1: Initialize the Environment
Open your terminal (Command Prompt, PowerShell, or Terminal) and navigate to your project folder.
Create a Virtual Environment (Recommended):

Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

Step 2: Install Dependencies
Install the required libraries (Flask for the web server, Pillow for image processing).

Bash:
pip install Flask Pillow

Step 3: Run the Application
Start the local server by running the app file.

Bash:
python app.py (py app.py)
You should see a success message indicating the server is running on http://127.0.0.1:5000.

------------------------------------------------------------------------------------------------

4. How to Use

1. Open Browser: Go to http://127.0.0.1:5000.
2. Select Images: Click "📂 Select Images" and choose files from your computer.
3. Choose Settings:
    Format: Select WebP (recommended), JPEG, or PNG.
    Quality Slider: Drag to adjust.
        Tip: For PNG, drag below 90% to enable "High Compression Mode" (Color reduction).
4. Convert: Click the green "⚡ Convert All" button.
5. Download:
    Click "Download" on specific cards.
    Or click "⬇ Zip" in the top bar to download all processed images at once.

------------------------------------------------------------------------------------------------

5. Troubleshooting Common Errors
Error Message	Cause	Solution
TemplateNotFound: index.html	Flask cannot find the HTML file.	Ensure index.html is inside a folder named templates.

ModuleNotFoundError	            Libraries are missing.	            Run pip install Flask Pillow again.
OSError: [Errno 98] 
Address already in use	        The port 5000 is busy.	            Edit app.py (last line) and change port=5000 to port=5001.
