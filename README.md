# Kidney Disease Classification - End-to-End ML Deployment

An end-to-end deep learning project for kidney disease classification using CNN, MLflow, and DVC with Docker and CI/CD.

## Project Overview

This project implements a complete machine learning pipeline for classifying kidney CT scan images as Normal or Tumor using deep learning. The project demonstrates modern MLOps practices including:

- **Data Ingestion**: Download and extract dataset from Google Drive
- **Data Preparation**: Image preprocessing and augmentation
- **Model Training**: Transfer learning with VGG16
- **Model Evaluation**: Performance metrics and predictions
- **Deployment**: Flask web application with Docker
- **CI/CD**: GitHub Actions for automated testing and deployment
- **MLOps**: MLflow for experiment tracking and DVC for pipeline management

## Project Structure

```
.
├── app.py                    # Flask web application
├── main.py                   # Training entry point
├── setup.py                  # Package setup
├── requirements.txt          # Python dependencies
├── Dockerfile               # Docker configuration
├── dvc.yaml                 # DVC pipeline definition
├── config/
│   ├── config.yaml          # Main configuration
│   └── params.yaml          # Training parameters
├── src/
│   └── cnn_classifier/
│       ├── components/      # ML pipeline components
│       ├── config/          # Configuration management
│       ├── constants/       # Project constants
│       ├── entity/          # Data classes
│       ├── pipeline/        # Training/prediction pipelines
│       └── utils/           # Utility functions
├── templates/
│   └── index.html          # Web interface
├── .github/
│   └── workflows/
│       └── ci_cd.yaml      # CI/CD pipeline
└── model/                   # Trained models
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd kidney-disease-classification
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Training

Run the complete training pipeline:
```bash
python main.py
```

### Web Application

Start the Flask web server:
```bash
python app.py
```

The application will be available at `http://localhost:8000`

### Docker

Build and run with Docker:
```bash
docker build -t kidney-classifier .
docker run -p 8000:8000 kidney-classifier
```

## MLOps Integration

### DVC Pipeline

Run the DVC pipeline:
```bash
dvc repro
```

### MLflow

Start MLflow tracking server:
```bash
mlflow server
```

Then access MLflow UI at `http://localhost:5000`

## Model Details

- **Architecture**: VGG16 (Transfer Learning)
- **Input Size**: 224x224x3
- **Classes**: Normal, Tumor
- **Framework**: TensorFlow/Keras

## CI/CD

The project includes GitHub Actions workflow for:
- Running tests
- Linting code
- Building Docker image
- Deploying to production

## License

MIT License
