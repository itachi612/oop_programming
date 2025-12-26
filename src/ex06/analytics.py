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

    
    def __check_head(self, to_list):
        if (to_list[0][0]).isdigit():
                logging.info('Заголовка нет')
                return False
        logging.info('Заголовок есть')
        return True
    

    def file_reader(self, has_header = True):
        try:
            self.__check_file()
            l = []

            with open(self.path, 'r') as f:
                lines = f.readlines()
                
                
                if has_header and self.__check_head([lines[0].strip().split(',')]):
                    lines = lines[1:]

                for line in lines:
                    raw = line.strip().split(',')
                    l.append([int(raw[0]), int(raw[1])])
            logging.info(f'Файл прочитан, содержаение: {l}')
            return l
        except Exception as e:
            print(e)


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
            return self.heads / total , self.tails / total 

class Analytics(Research):
    def predict_random(self, digit):
        
        random_list = []
        for i in range(digit):
            rand = randint(0,1)
            if rand == 0:
                random_list.append([0, 1])
            else:
                random_list.append([1, 0])
        
        logging.info(f'Random_list = {random_list}')
        return random_list
    
    def predict_last(self, random_list):
        logging.info(f'predict_last отработал, результат: {random_list[-1]}')
        return random_list[-1]
    
    def save_file(self, data, file_name, format):
        with open(f'{file_name}.{format}', 'w') as f:
            f.write(data)
        logging.info('Файл записан')

    def check_list(self, random_list):
        heads = 0
        tails = 0
        for element in random_list:
            if element[0] == 0:
                tails += 1
            else:
                heads += 1
        logging.info(f'Check_list получил следующее {heads} {tails}')
        return heads, tails