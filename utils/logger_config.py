import logging
import os

def setup_logger():
    if not os.path.exists("logs"):
        os.makedirs("logs")
    
    logging.basicConfig(
        filename="logs/test_execution.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        filemode="w"
    )
    return logging.getLogger("SauceDemoTests")