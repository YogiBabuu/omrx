from datetime import timedelta, date 

import os
import configparser
import eikon as ek
import pandas as pd

class ek_app:

    _current_dir = os.getcwd()
    __instance = None


    def __get_config():
        config = configparser.ConfigParser()
        config.read('config/eikon_config.ini')
        return config


    def __new__(cls, connection = None):
        
        if ek_app.__instance == None:
            ek_app.__instance = object.__new__(cls)

        config = cls.__get_config()
        
        ek.set_app_key(config['eikon']['app_key'])

        connection = ek
                
        ek_app.__instance.eikon_connection = connection
        
        return ek_app.__instance



class ert_retriever:

    input_list = []
    attribute_list = []

    def __init__(self):
        self.eikon = ek_app().eikon_connection

    def set_input_parameters(self, input_list, attribute_list):
        self.input_list = input_list
        self.attribute_list = attribute_list

    def get_fids_from_ric(self):

        output = pd.DataFrame() 
        total = 0

        for i in range(0, len(self.input_list), 1000):
            
            data, err = self.eikon.get_data(self.input_list[i:i+1000], self.attribute_list)
            
            total += len(data)
            print(str(len(data)) + ' records extracted. Total: ' + str(total))

            output = output.append(data)

            return output

