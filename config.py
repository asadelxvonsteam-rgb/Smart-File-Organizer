"""Configuration settings for the Smart File Organizer."""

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

def get_category(ext):
    """Returns the category for a given file extension."""
    if not ext:
        return 'Others'
    return FILE_CATEGORIES.get(ext.lower().strip(), 'Others')
