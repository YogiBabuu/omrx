
import mechanize
import configparser
from datetime import datetime

class omrx_browser:

    def __init__(self):

        self.config = self.__get_config()
        self.date = self.__get_today_date()
        self.url = self.__get_url()
        self.__get_logged_browser()

    def __get_config(self):

        config = configparser.ConfigParser()
        config.read('config/browser_config.ini')
        return config
    
    def __get_url(self):

        return self.config['browser']['url']

    def __url_bulider(self, code):
           
        return f"{self.url}?IndexSymbol={code}&Date={self.date}&Type=PIPE&FileType=SOD"

    def __get_today_date(self):

        return datetime.today().strftime('%Y-%m-%d')
        

    def __get_logged_browser(self):

        br = mechanize.Browser()
        br.open(self.config['browser']['url'])
        br.select_form(nr=0)

        br.form['txtUsername'] = self.config['credentials']['id']
        br.form['txtPassword'] = self.config['credentials']['password']

        br.submit()

        self.logged_browser = br
        


        return br


    def get_web_data(self, code):

        url = self.__url_bulider(code)

        self.logged_browser.open(url)

        resp = self.logged_browser.response().read()

        return resp  

    def download_web_data(self, byte_stream, code, path):

        with open(f'{path}\{code}.txt', 'wb') as f:
            f.write(byte_stream)