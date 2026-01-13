"""
Healthcare Access Gap Analysis - Main Execution Script

This script runs the entire analysis pipeline from data exploration to visualization.

Author: Your Name
Date: January 2026
"""

import os
import sys
import subprocess
import logging
from pathlib import Path
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('outputs/project.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class HealthcareAnalysisPipeline:
    """
    Main pipeline to execute all notebooks in sequence.
    """
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.notebooks_dir = self.project_root / 'notebooks'
        self.notebooks = [
            '01_data_exploration.ipynb',
            '02_data_cleaning.ipynb',
            '03_feature_engineering.ipynb',
            '04_analysis_visualization.ipynb'
        ]
        
    def check_dependencies(self):
        """Check if required directories and files exist."""
        logger.info("Checking project structure...")
        
        # Check data directory
        data_dir = self.project_root / 'data' / 'raw'
        if not data_dir.exists():
            logger.error(f"Data directory not found: {data_dir}")
            return False
            
        # Check for datasets
        required_files = [
            'eurostat_demographics.csv',
            'eurostat_hospital_beds.csv',
            'eurostat_physicians.csv'
        ]
        
        for file in required_files:
            file_path = data_dir / file
            if not file_path.exists():
                logger.error(f"Required file not found: {file}")
                return False
            else:
                logger.info(f"✓ Found: {file}")
        
        # Check if notebooks exist
        for notebook in self.notebooks:
            nb_path = self.notebooks_dir / notebook
            if not nb_path.exists():
                logger.error(f"Notebook not found: {notebook}")
                return False
        
        logger.info("All dependencies checked successfully")
        return True
    
    def run_notebook(self, notebook_name):
        """
        Execute a Jupyter notebook using nbconvert.
        
        Args:
            notebook_name (str): Name of the notebook to execute
        
        Returns:
            bool: True if successful, False otherwise
        """
        
        logger.info(f"Executing: {notebook_name}")
        notebook_path = self.notebooks_dir / notebook_name
        
        try:
            # Execute notebook
            result = subprocess.run([
                'jupyter', 'nbconvert',
                '--to', 'notebook',
                '--execute',
                '--inplace',
                str(notebook_path)
            ], capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                logger.info(f" {notebook_name} executed successfully")
                return True
            else:
                logger.error(f"✗ Error executing {notebook_name}")
                logger.error(result.stderr)
                return False
                
        except subprocess.TimeoutExpired:
            logger.error(f"Timeout executing {notebook_name}")
            return False
        except Exception as e:
            logger.error(f"Exception: {str(e)}")
            return False
    
    def create_output_dirs(self):
        """Create necessary output directories."""
        logger.info("Creating output directories...")
        
        dirs = [
            'data/processed',
            'outputs/figures',
            'outputs/reports'
        ]
        
        for dir_path in dirs:
            full_path = self.project_root / dir_path
            full_path.mkdir(parents=True, exist_ok=True)
            logger.info(f"Created/verified: {dir_path}")
    
    def run_pipeline(self):
        """Execute the complete analysis pipeline."""
        start_time = datetime.now()
        logger.info("HEALTHCARE ACCESS GAP ANALYSIS PIPELINE")
        logger.info(f"Start time: {start_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Step 1: Check dependencies
        if not self.check_dependencies():
            logger.error("Dependency check failed. Exiting.")
            return False
        
        # Step 2: Create output directories
        self.create_output_dirs()
        
        # Step 3: Execute notebooks in sequence
        logger.info("\nStarting notebook execution...\n")
        
        for i, notebook in enumerate(self.notebooks, 1):
            logger.info(f"Step {i}/{len(self.notebooks)}: {notebook}")
            
            success = self.run_notebook(notebook)
            
            if not success:
                logger.error(f"\nPipeline failed at: {notebook}")
                logger.error("Please check the error logs above.")
                return False
            
            logger.info("")  # Empty line for readability
        
        # Pipeline completed
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        logger.info("PIPELINE COMPLETED SUCCESSFULLY!")
        logger.info(f"End time: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info(f"Total duration: {duration:.2f} seconds")
        logger.info(f"\nOutputs saved in:")
        logger.info(f"  - data/processed/")
        logger.info(f"  - outputs/figures/")
        logger.info(f"  - outputs/reports/")
        
        return True


def main():
    """Main entry point."""
    print("Healthcare Access Gap Analysis")
    
    # Initialize pipeline
    pipeline = HealthcareAnalysisPipeline()
    
    # Run pipeline
    success = pipeline.run_pipeline()
    
    if success:
        print("\n Analysis completed successfully!")
        print("Check the outputs/ directory for results.")
        sys.exit(0)
    else:
        print("\n Analysis failed!")
        print("Check project.log for details.")
        sys.exit(1)


if __name__ == "__main__":
    main()
