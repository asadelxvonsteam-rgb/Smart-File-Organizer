import os
import shutil
import logging
import argparse

# Set up logging to output to console
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Define file categories mapping extension to folder name
FILE_CATEGORIES = {
    # Images
    '.jpg': 'Images', '.jpeg': 'Images', '.png': 'Images', '.gif': 'Images', 
    '.bmp': 'Images', '.svg': 'Images', '.webp': 'Images',
    # Documents
    '.pdf': 'Documents', '.doc': 'Documents', '.docx': 'Documents', 
    '.txt': 'Documents', '.ppt': 'Documents', '.pptx': 'Documents', 
    '.xls': 'Documents', '.xlsx': 'Documents', '.csv': 'Documents',
    # Videos
    '.mp4': 'Videos', '.mkv': 'Videos', '.avi': 'Videos', '.mov': 'Videos',
    # Audio
    '.mp3': 'Audio', '.wav': 'Audio', '.flac': 'Audio', '.aac': 'Audio',
    # Archives
    '.zip': 'Archives', '.tar': 'Archives', '.gz': 'Archives', '.rar': 'Archives', '.7z': 'Archives',
    # Code
    '.py': 'Code', '.js': 'Code', '.html': 'Code', '.css': 'Code', 
    '.cpp': 'Code', '.java': 'Code', '.json': 'Code'
}

def organize_directory(target_dir):
    """
    Scans the target directory and moves files into categorized subfolders.
    """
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
        ext = ext.lower().strip()
        
        # Determine the target folder category
        # If the file has no extension or is unrecognized, categorize as 'Others'
        category = FILE_CATEGORIES.get(ext, 'Others')
        if not ext:
            category = 'Others'
            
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

        target_file_path = os.path.join(target_folder, item)
        
        # Move the file with safe handling for existing files
        try:
            # Check if file with same name already exists in target
            if os.path.exists(target_file_path):
                # Append a counter to avoid overwriting files with the same name
                base_name, file_ext = os.path.splitext(item)
                counter = 1
                while os.path.exists(target_file_path):
                    new_name = f"{base_name}_{counter}{file_ext}"
                    target_file_path = os.path.join(target_folder, new_name)
                    counter += 1

            shutil.move(item_path, target_file_path)
            logging.info(f"Moved: '{item}' -> '{category}/{os.path.basename(target_file_path)}'")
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
