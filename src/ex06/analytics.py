from random import randint
import os
import logging
import requests

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(message)s',
    filename = 'analytics.log',
    filemode='w'
    )

class Research():

    def __init__(self, path = None):
        self.path = path

    def __check_file(self):
        if not os.path.exists(self.path):
            logging.info('Файл не найден!!!!')
            raise FileNotFoundError('Файл не найден.')
        logging.info('Файл найден все норм')

    
    def __check_head(self, file):
        check = (file.readline()).strip().split(',')
        if len(check) != 2 or check[0].isdigit() or check[1].isdigit():
            logging.info(f'Не правильный формат заголовка')
            raise ValueError('Не правильный формат заголовка')
        logging.info('Заголовок правильный')
    

    def __check_values(self, file):
        lines = file.readlines()
        l = []
        for line in lines:
            raw = line.strip().split(',')
            if not (raw in [['0', '1'], ['1', '0']]):
                raise ValueError('Не правильный формат значений')
            l.append([int(raw[0]), int(raw[1])])
        logging.info(f'Правильный формат значений')
        return l

    def file_reader(self, has_header = True):
        
        self.__check_file()

        with open(self.path, 'r') as f:
            if has_header:
                self.__check_head

            content = self.__check_values
            logging.info(f'Файл прочитан, содержаение: {content}')
            return content     
                    

    def send_to_tg(self, token, chat_id, message):
        url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={message}"
        requests.get(url).json()


    
    class Calculations():
        def __init__(self, data):
            self.heads = 0
            self.tails = 0
            self.data = data
            logging.info('Выполнен __init__')

        def counts(self):
            for element in self.data:
                if element[0] == 1:
                    self.heads += 1
                elif element[0] == 0:
                    self.tails += 1
            logging.info(f'Heads = {self.heads}, Tails =  {self.tails}')
            return self.heads, self.tails
                
        def fractions(self):
            total = self.heads + self.tails
            logging.info(f'Получившиеся соотношения:{self.heads / total}, {self.tails / total}, всего: {total}')
            return round(self.heads / total,4) , round(self.tails / total,4) 

class Analytics(Research.Calculations):
    def predict_random(self, digit):
        
        random_list = []
        for _ in range(digit):
            if randint(0, 1):
                random_list.append([1, 0])
            else:
                random_list.append([0, 1])
        
        logging.info(f'Random_list = {random_list}')
        return random_list
    
    def predict_last(self, random_list):
        logging.info(f'predict_last отработал, результат: {random_list[-1]}')
        return random_list[-1]
    
    def save_file(self, data, file_name, format):
        with open(f'{file_name}.{format}', 'w') as f:
            f.write(data)
        logging.info('Файл записан')