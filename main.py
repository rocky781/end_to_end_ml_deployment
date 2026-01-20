"""
Main entry point for the Kidney Disease Classification Project.
This script runs the training pipeline.
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from src.cnn_classifier.pipeline import TrainingPipeline
from src.cnn_classifier.utils import logger


def main():
    """
    Main function to run the training pipeline.
    """
    try:
        logger.info("=" * 60)
        logger.info("Kidney Disease Classification - Training")
        logger.info("=" * 60)
        
        # Run training pipeline
        pipeline = TrainingPipeline()
        history = pipeline.run()
        
        logger.info("Training completed successfully!")
        
        # Print training history
        logger.info("\nTraining History:")
        for metric, values in history.items():
            logger.info(f"{metric}: {values}")
        
        return 0
        
    except Exception as e:
        logger.error(f"Training failed with error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
