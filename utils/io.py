import pandas as pd
import os
from functools import partial
import zipfile
from typing import Optional
from matplotlib.figure import Figure
from config import RAW_DATA_DIR, PROCESSED_DATA_DIR, MODEL_DIR, DATA_VIZ_DIR


def save_fig(fig:Figure, file_name:str, folder:Optional[str]=None, **save_kwargs)-> str:
    """
    Save a matplotlib figure to a file.
    
    Args:
        fig (Figure): The matplotlib figure to save.
        file_name (str): The name of the file to save the figure as.
        folder (str): The folder where the figure will be saved.
    
    Returns:
        str
    """
    
    if folder is not None:
        if not os.path.exists(folder):
            raise FileNotFoundError(f"The folder '{folder}' does not exist.")
    
    file_path: str = os.path.join(folder, file_name) if folder else file_name
    fig.savefig(file_path, **save_kwargs)
    assert os.path.isfile(file_path), f"File {file_path} not found after saving"

    return file_path

def save_fig_to_data_viz(fig:Figure, file_name:str, **save_kwargs)-> str:
    """
    Save a matplotlib figure to a file in DATA_VIZ_DIR.
    
    Args:
        fig (Figure): The matplotlib figure to save.
        file_name (str): The name of the file to save the figure as.
    
    Returns:
        str
    """
    
    return save_fig(fig, file_name, folder=DATA_VIZ_DIR, **save_kwargs)

def read_csv(file_name:str, folder:Optional[str]=None, **read_kwargs)->pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.
    
    Args:
        file_name (str): The name of the CSV file to load.
        folder (str): The folder where the CSV file is located.
    
    Returns:
        pd.DataFrame: The loaded DataFrame.
    """

    if not file_name.endswith('.csv'):
        raise ValueError("The file name must end with '.csv'")
    
    file_path: str = os.path.join(folder, file_name) if folder else file_name

    if folder is not None:
        if not os.path.exists(folder):
            raise FileNotFoundError(f"The folder '{folder}' does not exist.")
    

    if not os.path.exists(file_path):   
        raise FileNotFoundError(f"The file '{file_name}' does not exist in the folder '{folder}'.")

    df: pd.DataFrame = pd.read_csv(file_path, **read_kwargs)
    return df



def save_csv(df:pd.DataFrame, file_name:str, folder:Optional[str]=None, **save_kwargs)-> None:
    """
    Save a DataFrame to a CSV file.
    
    Args:
        file_name (str): The name of the CSV file to save.
        folder (str): The folder where the CSV file will be saved.
    
    Returns:
        None
    """
    
    if not file_name.endswith('.csv'):
        raise ValueError("The file name must end with '.csv'")
    
    file_path: str = os.path.join(folder, file_name) if folder else file_name

    if folder is not None:
        if not os.path.exists(folder):
            raise FileNotFoundError(f"The folder '{folder}' does not exist.")

    df.to_csv(file_path, index=False)

    assert os.path.isfile(file_path)


def unzip_file(zip_file_path:str, file_to_extract:str, final_f_name:str, save_folder:str)->str:
    """
    Extracts a specific file from a zip archive and saves it with a new name in a specified folder.

    Args:
        zip_file_path (str): The path to the zip file (relative to the save folder).
        file_to_extract (str): The name of the file to extract from the zip archive.
        final_f_name (str): The new name to assign to the extracted file.
        save_folder (str): The folder where the extracted file will be saved.

    Returns:
        str: The full path to the extracted and renamed file.

    Raises:
        ValueError: If the specified file to extract is not found in the zip archive.

    Notes:
        - If a file with the final name already exists in the save folder, the function will return its path without extracting the file again.
        - The function renames the extracted file to the specified final name.
    """

    if not os.path.exists(save_folder):
        raise FileNotFoundError(f"The folder '{save_folder}' does not exist.")

    final_f_path: str=os.path.join(save_folder, final_f_name)
    if os.path.exists(final_f_path):
        return final_f_path

    zip_file_path = os.path.join(save_folder, zip_file_path)
    with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
        file_list: list[str] = zip_ref.namelist()
        if file_to_extract not in file_list:
            raise ValueError(f'Arquivo {file_to_extract} indisponível no zip')    
        zip_ref.extract(file_to_extract, save_folder)
        extrated_path = os.path.join(save_folder, file_to_extract)
        os.rename(extrated_path, final_f_path)

        assert os.path.isfile(final_f_path), f"File {final_f_path} not found after extraction"

        return final_f_path
    
def unzip_file_from_raw(zip_file_path:str, file_to_extract:str, final_f_name:str, save_folder:str)->str:
    """
    Unzips a file from the raw data directory.

    Args:
        zip_file_path (str): The path to the zip file (relative to the raw data directory).
        file_to_extract (str): The name of the file to extract from the zip archive.
        final_f_name (str): The new name to assign to the extracted file.

    Returns:
        str: The full path to the extracted and renamed file.
    """

    zip_file_path = os.path.join(RAW_DATA_DIR, zip_file_path)
    if not os.path.exists(zip_file_path):
        raise FileNotFoundError(f"The zip file '{zip_file_path}' does not exist.")

    return unzip_file(zip_file_path, file_to_extract, final_f_name, save_folder)
    
    
read_csv_from_raw = partial(read_csv, folder=RAW_DATA_DIR)
save_csv_to_raw = partial(save_csv, folder=RAW_DATA_DIR)
read_csv_from_processed = partial(read_csv, folder=PROCESSED_DATA_DIR)
save_csv_to_processed = partial(save_csv, folder=PROCESSED_DATA_DIR)
read_csv_from_model = partial(read_csv, folder=MODEL_DIR)
save_csv_to_model = partial(save_csv, folder=MODEL_DIR)
read_csv_from_viz = partial(read_csv, folder=DATA_VIZ_DIR)
save_csv_to_viz = partial(save_csv, folder=DATA_VIZ_DIR)

