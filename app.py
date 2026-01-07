from flask import Flask, render_template, request, jsonify
from PIL import Image
import io
import base64

app = Flask(__name__)

def get_size_format(b, factor=1024, suffix="B"):
    for unit in ["", "K", "M", "G", "T", "P", "E", "Z"]:
        if b < factor:
            return f"{b:.2f}{unit}{suffix}"
        b /= factor
    return f"{b:.2f}Y{suffix}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert-single', methods=['POST'])
def convert_single():
    file = request.files.get('image')
    target_format = request.form.get('format', 'webp').lower()
    
    # Get quality from frontend (default to 80 if missing)
    try:
        quality_val = int(request.form.get('quality', 80))
    except ValueError:
        quality_val = 80

    if not file:
        return jsonify({"error": "No file uploaded"}), 400

    try:
        img = Image.open(file.stream)
        
        # Get original size securely
        file.seek(0, 2) # Seek to end
        original_bytes = file.tell()
        file.seek(0) # Reset to start

        # Handle Color Modes
        if target_format in ['jpeg', 'jpg']:
            img = img.convert('RGB')
        else:
            if img.mode not in ('RGBA', 'RGB'):
                img = img.convert('RGBA')

        output_buffer = io.BytesIO()
        mime_type = "image/jpeg" # default

        # --- COMPRESSION LOGIC ---
        if target_format == 'webp':
            # method=6 is best compression algorithm. quality determines detail loss.
            img.save(output_buffer, format='WEBP', quality=quality_val, method=6, lossless=False)
            mime_type = "image/webp"
            
        elif target_format == 'png':
            # PNG COMPRESSION STRATEGY:
            # Standard PNG is lossless. To reduce size via "Quality", we use Quantization (Color Reduction).
            
            # If Quality is < 90, we convert to 256-color palette mode (like TinyPNG)
            if quality_val < 90:
                # method=2 (Fast Octree) provides good results for transparency
                img = img.quantize(colors=256, method=2)
            
            # We always use compress_level=9 (Max effort) because it is lossless and just takes CPU time
            img.save(output_buffer, format='PNG', optimize=True, compress_level=9)
            mime_type = "image/png"
        
        else:
            # JPEG
            img.save(output_buffer, format='JPEG', quality=quality_val, optimize=True)
            mime_type = "image/jpeg"

        # Calculate Stats
        new_size_bytes = output_buffer.tell()
        savings = original_bytes - new_size_bytes
        savings_percent = (savings / original_bytes) * 100

        output_buffer.seek(0)
        b64_data = base64.b64encode(output_buffer.read()).decode('utf-8')

        return jsonify({
            "success": True,
            "filename": file.filename.rsplit('.', 1)[0] + "." + target_format,
            "original_size": get_size_format(original_bytes),
            "new_size": get_size_format(new_size_bytes),
            "savings_percent": f"{savings_percent:.1f}%",
            "image_data": b64_data,
            "mime_type": mime_type
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)