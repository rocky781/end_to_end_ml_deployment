"""
Flask Application for Kidney Disease Classification
This is the web application that serves the model predictions.
"""
import os
import sys
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from src.cnn_classifier.pipeline.prediction_pipeline import PredictionPipeline
from src.cnn_classifier.utils import logger

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Create upload folder
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize prediction pipeline
prediction_pipeline = None


def allowed_file(filename):
    """Check if the file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Render the home page."""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """
    Handle prediction request.
    Accepts image file and returns prediction result.
    """
    global prediction_pipeline
    
    try:
        # Initialize prediction pipeline if not already done
        if prediction_pipeline is None:
            logger.info("Initializing prediction pipeline...")
            prediction_pipeline = PredictionPipeline()
            prediction_pipeline.load_model()
        
        # Check if image file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            # Save the uploaded file
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            logger.info(f"Processing file: {filepath}")
            
            # Make prediction
            result = prediction_pipeline.predict(filepath)
            
            # Clean up uploaded file
            try:
                os.remove(filepath)
            except:
                pass
            
            return jsonify(result)
        else:
            return jsonify({'error': 'Invalid file type'}), 400
            
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'message': 'Kidney Disease Classification API is running'})


def main():
    """Run the Flask application."""
    app.run(host='0.0.0.0', port=8000, debug=True)


if __name__ == '__main__':
    main()
