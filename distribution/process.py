#import eikon_request
import configparser
import utils as ut
import pandas as pd
from web_browser import omrx_browser
from progress.bar import Bar

import os

class omrx_app:

    def __init__(self):

        self.process_name = ut.get_process_date()

        self.process_config = 'config/process_config.ini'
        self.source_data_dir = 'source_data'
        self.process_path = None
        self.source_data_path = None

        self.config = self.__get_config()
        self.index_list = self.__get_index_list()
        self.ric_list = self.__get_ric_list()

        

    def create_process_directories(self):

        base_path = os.getcwd()

        self.process_path = ut.create_dir(base_path, self.process_name)

        self.source_data_path = ut.create_dir(self.process_path, self.source_data_dir)


    def __get_index_list(self):
        
        #index_list = self.config['scope']['index'].split('|')
        index_list = ut.get_keys_list(self.config, 'scope')

        return index_list

    def __get_ric_list(self):
        
        #index_list = self.config['scope']['index'].split('|')
        ric_list = ut.get_values_list(self.config, 'scope')

        return ric_list


    def __get_config(self):

        config = configparser.ConfigParser()
        config.read(self.process_config)
        return config    


    def get_data_from_web(self):

        web = omrx_browser()

        #index_list = self.__get_index_list()
    
        with Bar('Downloading', max=len(self.index_list)) as bar:

            for idx in self.index_list:

                web_stream = web.get_web_data(idx)
                web.download_web_data(web_stream, idx, self.source_data_path)

                bar.next()
    
    def get_files_to_one_df(self):
        
        source_files = ut.get_files_from_dir(app.source_data_path)  

        dfs = []

        for file in source_files:

            df = ut.read_from_line_to_end(f'{self.source_data_path}\{file}', 'Trade Date')    

            df['RIC'] = self.config['scope'][file.replace('.txt','')]

            df.fillna(0, inplace=True)     

            df = df.replace(r'^\s*$', '0', regex=True)

            df['Index Duration'] =  round(float(df['Index Duration']), 2)
            df['Index Yield'] =  round(float(df['Index Yield']), 2)

            dfs.append(df)

        result_df = pd.concat(dfs)

        return result_df


    def create_old_file(self, df):

        headers = self.create_old_file_headers()

        df = df.rename(columns={'Index Duration': 'GEN_VAL1', 'Index Yield': 'GEN_VAL3'})

        melt_old_df = pd.melt(df, id_vars = ['RIC'], value_vars = ['GEN_VAL1', 'GEN_VAL3'])

        df_list = [headers, melt_old_df]

        for df in df_list:
            df.to_csv(self.process_name + '\OLD.csv', header=False, index=False, mode='a')


    def create_old_file_headers(self):

        df = pd.DataFrame(data = ['!DATABASE LOCATION RAQ59','KEY=RIC'], columns= ['DUMMY_COLUMN'])

        return df

    def create_new_file(self, df):

        df = df.rename(columns={'Index Duration': 'GEN_VAL1/value', 'Index Yield': 'GEN_VAL3/value'})

        df['DOMAIN'] = 'MARKET_PRICE'
        df_out = df.loc[:, ['RIC', 'GEN_VAL3/value','GEN_VAL1/value', 'DOMAIN']]

        df_out.to_csv(self.process_name + '\\NEW.csv', index=False)

    def process_files(self):

        df = app.get_files_to_one_df()

        self.create_old_file(df)
        self.create_new_file(df)

        return 'completed'


if __name__ == '__main__':

    print('Process Started...')
    app = omrx_app()

    app.create_process_directories()

    app.get_data_from_web()

    print('Processing...')

    app.process_files()

    # df = app.get_files_to_one_df()

    # app.create_old_file(df)
    # app.create_new_file(df)

    print('Finished')





    

