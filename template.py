import os
from pathlib import Path

def create_project_structure():
    """
    Creates the complete folder structure for the kidney disease classification project.
    This follows the modular structure for ML projects with MLOps tools.
    """
    
    # Define project root
    project_root = Path(".")
    
    # Define folder structure
    folders = [
        ".github/workflows",
        "src/cnn_classifier/__pycache__",
        "src/cnn_classifier/components",
        "src/cnn_classifier/config",
        "src/cnn_classifier/constants",
        "src/cnn_classifier/entity",
        "src/cnn_classifier/pipeline",
        "src/cnn_classifier/utils",
        "config",
        "research",
        "templates",
        "artifacts",
        "model",
        "logs"
    ]
    
    # Create folders
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"Created folder: {folder}")
    
    # Define files to create (empty for now, will be filled later)
    files = [
        ".github/workflows/.gitkeep",
        "src/__init__.py",
        "src/cnn_classifier/__init__.py",
        "src/cnn_classifier/components/__init__.py",
        "src/cnn_classifier/config/__init__.py",
        "src/cnn_classifier/constants/__init__.py",
        "src/cnn_classifier/entity/__init__.py",
        "src/cnn_classifier/pipeline/__init__.py",
        "src/cnn_classifier/utils/__init__.py",
        "config/config.yaml",
        "config/params.yaml",
        "templates/index.html",
        "requirements.txt",
        "setup.py",
        "main.py",
        "app.py",
        "dvc.yaml",
        "Dockerfile"
    ]
    
    # Create files
    for file in files:
        file_path = Path(file)
        if not file_path.exists() or file_path.stat().st_size == 0:
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.touch()
            print(f"Created file: {file}")

if __name__ == "__main__":
    create_project_structure()
    print("\n✅ Project structure created successfully!")
