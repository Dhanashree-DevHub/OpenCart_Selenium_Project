import logging
import os


def LogGen():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        log_path = os.path.join(os.getcwd(), "Logs", "automation.log")
        file_handler = logging.FileHandler(log_path)
        formatter = logging.Formatter('%(asctime)s : %(levelname)s : %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

#### OR
# class LogGen:
#     @staticmethod
#     def loggen():
#         log_dir = "Logs"
#         os.makedirs(log_dir, exist_ok=True)
#         logging.basicConfig(filename=os.path.join(log_dir, "automation.log"),
#                             format='%(asctime)s - %(levelname)s - %(message)s',
#                             datefmt='%Y-%m-%d %H:%M:%S',
#                             force= True
#                             )
#         logger = logging.getLogger()
#         logger.setLevel(logging.INFO)
#         return logger