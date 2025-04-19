from dotenv import load_dotenv
import os


def load_env_var(varname:str, cp_example:bool=True)->str:
    """
    Load an environment variable from a .env file.
    
    Args:
        varname (str): The name of the environment variable to load.
    
    Returns:
        str: The value of the environment variable.
    """

    if not os.path.exists('.env'):
        if not cp_example:
            raise FileNotFoundError('.env file not found. Please create a .env file with the required variables.')
        else:
            with open('.env.example', 'r') as f:
                content: str = f.read()
            with open('.env', 'w') as f:
                f.write(content)

    load_dotenv()
    try:
        return os.environ[varname]
    except KeyError:
        raise RuntimeError(f'Environment variable {varname} not defined.')
    

def set_folder_to_gitignore(varname:str)->str:
    """
    Set up a .gitignore file to ignore folders.
    """
    varname = os.path.basename(varname)
    with open('.gitignore', 'r') as f:
        content  = f.read()
        if varname not in content:
            # Check if the folder is already in .gitignore
            # If not, add it
            if not os.path.exists('.gitignore'):
                with open('.gitignore', 'w') as f:
                    f.write(f'\n{varname}/\n')
            else:
                # Append the folder to .gitignore
                with open('.gitignore', 'a') as f:
                    f.write(f'{varname}/\n')
    return varname

def create_folder_if_not_exists(folder_path:str)->str:
    """
    Create a folder if it does not exist.
    
    Args:
        folder_path (str): The path of the folder to create.
    
    Returns:
        str: The path of the created folder.
    """
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    return folder_path

def load_folder_varname(varname:str, add_to_ignore:bool=False)->str:
    """
    Load a folder variable from an environment variable.
    
    Args:
        varname (str): The name of the environment variable to load.
    
    Returns:
        str: The path of the folder.
    """
    var_value = load_env_var(varname)
    folder_path = os.path.abspath(var_value)
    folder_path = create_folder_if_not_exists(folder_path)
    if add_to_ignore:
        # Add the folder to .gitignore
        set_folder_to_gitignore(folder_path)

    
    return folder_path




RAW_DATA_DIR: str=load_folder_varname('RAW_DATA_DIR', add_to_ignore=True)    
PROCESSED_DATA_DIR: str=load_folder_varname('PROCESSED_DATA_DIR', add_to_ignore=False)
MODEL_DIR: str=load_folder_varname('MODEL_DIR', add_to_ignore=False)   
DATA_VIZ_DIR: str=load_folder_varname('DATA_VIZ_DIR', add_to_ignore=False)  

GDRIVE_BASE_URL = 'https://drive.google.com/uc?id={file_id}'
MICRODADOS_SAEB_2019_URL: str = GDRIVE_BASE_URL.format(file_id='1dhySd0K91EzKDFOT6UvcQ8AzI4sDm3aY')
MICRODADOS_CENSO_ESCOLAR_2019_URL: str = GDRIVE_BASE_URL.format(file_id='1S0nSt5w0xjyVTJpviMijmqXiwX9DPsmj')


