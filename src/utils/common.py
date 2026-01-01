import os , sys , json , yaml , joblib 
from src import logger
from box import ConfigBox
from pathlib import Path
from typing import Annotated
from ensure import ensure_annotations

 
# load the yaml file and return as ConfigBox type 
def read_yaml(path_to_yaml : Path)-> ConfigBox:
    try:
        with open(path_to_yaml) as file:
            content=yaml.safe_load(file)
            logger.info(f'yaml file of path : {path_to_yaml} has been loaded successfuly')
            return ConfigBox(content)
    except Exception as e:
        raise e
        
        
# create directories 
@ensure_annotations
def create_dirs(paths : list , verbose=True):
    for d in paths:
        os.makedirs(d ,exist_ok=True)
        if verbose:
            logger.info(f'directory created of name {d}')
            
#save data at path 
@ensure_annotations
def save(path : Path, data : dict):
    with open(path) as file:
        json.dump(data , file ,indent=4)
        logger.info(f'file saved at path {path} sucessfully')
        
# load data a tpath
def load(path : Path):
    with open(path)as file:
        data=json.load(file)
        logger.info(f'file loaded of path {path}')
        return ConfigBox(data)