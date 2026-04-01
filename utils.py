import os
import shutil
import logging

def setup_logging():
    """Set up logging to output to console."""
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def safe_move(source_path, target_dir, filename):
    """
    Safely moves a file to the target directory. 
    If a file with the same name exists, it appends a counter.
    """
    target_file_path = os.path.join(target_dir, filename)
    
    # Check if file with same name already exists in target
    if os.path.exists(target_file_path):
        base_name, file_ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(target_file_path):
            new_name = f"{base_name}_{counter}{file_ext}"
            target_file_path = os.path.join(target_dir, new_name)
            counter += 1

    shutil.move(source_path, target_file_path)
    return target_file_path
