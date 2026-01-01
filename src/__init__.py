import os , sys , logging
from datetime import datetime
 
format_string= "[ %(asctime)s - %(levelname)s - %(module)s ] --> %(message)s "
log_dir= "logs"
filename=f'{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.log'
file_path=os.path.join(log_dir , filename)
os.makedirs(log_dir , exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format=format_string ,
    
    handlers=[
        logging.FileHandler(file_path),
        logging.StreamHandler(sys.stdout)
    ]
)
logger=logging.getLogger("DS-Logger")

