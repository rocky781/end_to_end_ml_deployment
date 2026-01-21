"""
Environment setup script for the project.
"""
import os
import sys
import subprocess


def install_requirements():
    """Install Python dependencies."""
    print("Installing requirements...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✓ Requirements installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing requirements: {e}")
        return False
    
    return True


def create_directories():
    """Create required directories."""
    directories = [
        "artifacts",
        "artifacts/data_ingestion",
        "model",
        "logs",
        "uploads"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created directory: {directory}")
    
    return True


def setup_environment():
    """Run full environment setup."""
    print("=" * 50)
    print("Setting up environment for Kidney Disease Classification")
    print("=" * 50)
    
    # Create directories
    print("\n1. Creating directories...")
    create_directories()
    
    # Install requirements
    print("\n2. Installing requirements...")
    if not install_requirements():
        print("Setup failed!")
        return False
    
    print("\n" + "=" * 50)
    print("✓ Environment setup completed!")
    print("=" * 50)
    
    return True


if __name__ == "__main__":
    success = setup_environment()
    sys.exit(0 if success else 1)
