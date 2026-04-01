import os
import logging
import argparse
from config import get_category
from utils import setup_logging, safe_move

def organize_directory(target_dir):
    """
    Scans the target directory and moves files into categorized subfolders.
    """
    setup_logging()
    
    if not os.path.exists(target_dir):
        logging.error(f"The directory '{target_dir}' does not exist.")
        return
    
    if not os.path.isdir(target_dir):
        logging.error(f"'{target_dir}' is not a directory.")
        return

    logging.info(f"Starting to organize directory: {target_dir}")
    
    moved_count = 0
    error_count = 0

    for item in os.listdir(target_dir):
        item_path = os.path.join(target_dir, item)
        
        # Skip directories to only process files
        if os.path.isdir(item_path):
            continue
            
        # Get file extension in lowercase
        _, ext = os.path.splitext(item)
        
        # Determine the target folder category
        category = get_category(ext)
            
        # Exception: Don't move the script itself if it's run in the same directory
        if os.path.abspath(item_path) == os.path.abspath(__file__):
            continue
        
        target_folder = os.path.join(target_dir, category)
        
        # Create category folder if it doesn't exist
        try:
            if not os.path.exists(target_folder):
                os.makedirs(target_folder)
                logging.info(f"Created directory: {target_folder}")
        except Exception as e:
            logging.error(f"Failed to create directory {target_folder}: {e}")
            error_count += 1
            continue
        
        # Move the file with safe handling for existing files
        try:
            final_path = safe_move(item_path, target_folder, item)
            logging.info(f"Moved: '{item}' -> '{category}/{os.path.basename(final_path)}'")
            moved_count += 1
        except Exception as e:
            logging.error(f"Error moving file '{item}': {e}")
            error_count += 1

    logging.info("Organization complete.")
    logging.info(f"Successfully moved: {moved_count} files.")
    if error_count > 0:
        logging.warning(f"Failed to move: {error_count} files.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize files in a directory into categorized subfolders.")
    parser.add_argument(
        "-d", "--directory", 
        nargs="?", 
        default=".", 
        help="The directory to organize (default: current directory)"
    )
    
    args = parser.parse_args()
    
    target_directory = os.path.abspath(args.directory)
    organize_directory(target_directory)
