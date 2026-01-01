import os
import logging
from pathlib import Path

list_of_file=[
    ".github/workflows/.gitkeep",
    "src/__init__.py",
    "src/components/__init__.py",
    "src/utils/__init__.py",
    "src/utils/common.py",
    "src/config/__init__.py",
    "src/config/configuration.py",
    "src/pipeline/__init__.py",
    "src/entity/__init__.py",
    "src/entity/config_the_entity.py",
    "src/constants/__init__.py",
    "config/config.yaml",
    "params.yaml",
    "schema.yaml",
    "main.py",
    "Dockerfile",
    "setup.py",
    "research/research.ipynb" 
]

for files in list_of_file:
    file=Path(files)
    filedir , filename= os.path.split(file)
    
    if filedir!="":
        os.makedirs(filedir , exist_ok=True)
        
    if (not os.path.exists(file)) or (os.path.getsize(file)== 0):
        with open(file , 'w')as f:
            pass
    else:
        pass