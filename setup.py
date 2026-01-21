"""
Setup script for Kidney Disease Classification Project.
This allows installing the package in development mode.
"""
from setuptools import setup, find_packages

setup(
    name="kidney-disease-classification",
    version="1.0.0",
    description="End-to-end deep learning project for kidney disease classification",
    author="Rakesh_A_RATHINAM_ARTS",
    author_email="rakesh@example.com",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "tensorflow>=2.12.0",
        "keras>=2.12.0",
        "numpy>=1.23.0",
        "pandas>=2.0.0",
        "matplotlib>=3.7.0",
        "opencv-python>=4.8.0",
        "Pillow>=10.0.0",
        "mlflow>=2.3.0",
        "dvc>=2.50.0",
        "pyyaml>=6.0",
        "python-box>=6.0.0",
        "gdown>=4.7.0",
        "tqdm>=4.65.0",
        "flask>=2.3.0",
        "flask-cors>=4.0.0",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
)
