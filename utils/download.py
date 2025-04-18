import requests
import os
import gdown
from config import RAW_DATA_DIR

def download_file(url: str, local_filename: str) -> str:
    """
    Download a file from a URL and save it locally.

    Args:
        url (str): The URL of the file to download.
        local_filename (str): The local path where the file will be saved.

    Returns:
        str: The local path of the downloaded file.
    """
    # Send a GET request to the URL
    with requests.get(url, stream=True) as r:
        r.raise_for_status()  # Raise an error for bad responses
        with open(local_filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024*3):  # 3 MB chunks
                f.write(chunk)
    assert os.path.exists(local_filename), f"File {local_filename} was not downloaded successfully."
    return local_filename


def download_gdrive_file(url: str, local_filename: str) -> str:
    """
    Download a file from Google Drive using gdown.
    Args:
        url (str): The Google Drive URL of the file to download.
        local_filename (str): The local path where the file will be saved.
    Returns:
        str: The local path of the downloaded file.
    """
 
    # Download the file using gdown
    gdown.download(url, local_filename, quiet=False)

    assert os.path.exists(local_filename), f"File {local_filename} was not downloaded successfully."

    return local_filename

def download_to_raw(url: str, filename: str, google_drive:bool=False) -> str:
    """
    Download a file from a URL and save it to the RAW_DATA_DIR.

    Args:
        url (str): The URL of the file to download.
        filename (str): The name of the file to save locally.

    Returns:
        str: The local path of the downloaded file.
    """
    # Define the path to save the downloaded file
    local_filename = os.path.join(RAW_DATA_DIR, filename)
    
    if os.path.exists(local_filename) and os.path.isfile(local_filename):
        print(f'File already downloaded: {local_filename}')
        return local_filename

    if google_drive:
        # Download the file using gdown
        return download_gdrive_file(url, local_filename)
    
    # Download the file
    return download_file(url, local_filename)