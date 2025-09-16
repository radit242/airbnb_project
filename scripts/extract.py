import os 
username = os.getenv("KAGGLE_USERNAME")
key = os.getenv("KAGGLE_KEY")

from kaggle.api.kaggle_api_extended import KaggleApi
import pandas as pd

def download_dataset(dataset_name, download_path):
    api = KaggleApi()
    api.authenticate()
    
    #make a directory if it doesnt exist 
    if not os.path.exists(download_path):
        os.makedirs(download_path)
    
    try:
        #download the dataset 
        api.dataset_download_files(dataset_name, path=download_path, unzip=True)
        print(f"Dataset '{dataset_name}' downloaded and extracted to '{download_path}'.")  

        #convert the files to dataset 
        supported_extensions = ['.csv', '.json', '.xlsx', '.xls']

        files = [f for f in os.listdir(download_path) if os.path.splitext(f)[1].lower() in supported_extensions]
        if not files:
            raise FileNotFoundError(f"No CSV, JSON, or Excel files found in {download_path}!")
        
        dataset = {}
        for file in files: 
            file_path = os.path.join(download_path, file)
            name = os.path.splitext(file)[0]
            ext = os.path.splitext(file)[1].lower()

            if ext == '.csv':
                dataset[name] = pd.read_csv(file_path)
            elif ext == '.json':
                dataset[name] = pd.read_json(file_path)
            elif ext in ['.xlsx', '.xls']:
                dataset[name] = pd.read_excel(file_path)
        print("done loading into dataframes")
        return dataset    
    
    #error handle 
    except Exception as e:
        raise RuntimeError(f'an unexpected error occured')


