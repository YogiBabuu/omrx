import os

import pandas as pd

from datetime import datetime

from os import listdir
from os.path import isfile, join

def get_files_from_dir(directory):

    files = [f for f in listdir(directory) if isfile(join(directory, f))]

    return files

def convert_omrx_to_df_test(code):

    values_one = []

    with open(f'{code}.txt', 'r') as f:

        parameter = f.readline()
        name = f.readline().split('|')[0]

        columns_one = f.readline().split('|')
        print(columns_one)

        while not f.readline().startswith('Trade Date'):
            
            print('pass')

            values_one.append(f.readline().split('|'))

        
        columns_two = f.readline().split('|')
        
        values_two = f.readline().split('|')

    df_one = pd.DataFrame(data=values_one, columns=columns_one)
    df_two = pd.DataFrame(data=values_two, columns=columns_two)

    return (df_one, df_two)



def read_from_to_line(io_stream, start_rgx, stop_rgx):

    data_file = open(io_stream)
    block = []
    found = False

    for line in data_file:
        if found:
            if line.strip().startswith(stop_rgx): 
                break
            block.append(line.replace('\n','').split('|'))
            
        else:
            if line.startswith(start_rgx):
                found = True
                block.append(line.replace('\n','').split('|'))

    df = pd.DataFrame(data=block[1:], columns=flatten(columns=block[0:1]))

   

    return df


def read_from_line_to_end(io_stream, start_rgx):

    data_file = open(io_stream)
    block = []
    found = False

    for line in data_file:
        if found:
            if line.strip() == '': 
                break
            block.append(line.replace('\n','').split('|'))
            
        else:
            if line.startswith(start_rgx):
                found = True
                block.append(line.replace('\n','').split('|'))
    
    #print(flatten(block[0:1]))

    df = pd.DataFrame(data=block[1:], columns=flatten(block[0:1]))

    return df


def create_dir(base_dir, new_folder):
        
    new_dir = os.path.join(base_dir, new_folder)
    
    os.mkdir(new_dir)

    return new_dir


def get_process_date():

    now = datetime.now()
    
    return now.strftime('%d%b%Y_%H%M%S')
    

def flatten(xss):
    return [x for xs in xss for x in xs]



def move_column(df, to_col_idx, from_col_name):

    col_to_move = df.pop(from_col_name)
    df.insert(to_col_idx, from_col_name, col_to_move)



def get_values_list(config, section):

    field_values = [x for x in list(config[section].values())]
    #field_values = [list(map(int, item[1].split('|'))) for item in list(self._config[section].items())]
    return field_values

def get_keys_list(config, section):

    field_keys = [x for x in list(config[section].keys())]
    #field_keys = [item[0].split('|')[0] for item in list(self._config[section].items())]
    return field_keys