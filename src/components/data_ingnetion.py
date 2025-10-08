from src.exception import custom_error_message
import pandas as pd
from dataclasses import dataclass
import os
import sys
from sklearn.model_selection import train_test_split
from src.logger import logging
@dataclass
class dataIntegrationCongig:
    train_dataPath: str = os.path.join('artifacts','data', 'train.csv')
    test_dataPath: str = os.path.join('artifacts','data', 'test.csv')
    raw_dataPath: str = os.path.join('artifacts','data', 'raw.csv')

class dataIntegration:
    def __init__(self):
        self.integration_Config = dataIntegrationCongig()
    
    def initiate_data_integration(self):
        logging.info("Logging statred for data integration")
        try:
            df = pd.read_csv(r'notebook\data\stud.csv')
            logging.info('input data read')
            os.makedirs(os.path.dirname(self.integration_Config.raw_dataPath), exist_ok=True)
            df.to_csv(self.integration_Config.raw_dataPath, index=False, header=True)
            logging.info('path and raw data done')
            train_data, test_data = train_test_split(df, test_size=0.2, random_state=13)
            logging.info('test and train data splitted')
            df.to_csv(self.integration_Config.test_dataPath, index= False, header= True)
            df.to_csv(self.integration_Config.train_dataPath, index= False, header= True)
            logging.info('ignetion of data completed')
            return(
                self.integration_Config.train_dataPath,
                self.integration_Config.test_dataPath
            )
        except Exception as e:
            raise custom_error_message(e, sys)
        

if __name__ == "__main__":
    obj = dataIntegration()
    train_data, test_data = obj.initiate_data_integration()
