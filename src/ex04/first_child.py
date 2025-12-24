import sys
from random import randint
import os

class Research():

    def __init__(self, path):
        self.path = path

    def __check_file(self):
        if not os.path.exists(self.path):
            raise FileNotFoundError('Файл не найден.')
    
    def __check_head(self, to_list):
        if (to_list[0][0]).isdigit():
                return False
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

            return l
        except Exception as e:
            print(e)
    
    class Calculations():

        def __init__(self, data):
            self.heads = 0
            self.tails = 0
            self.data = data

        def counts(self):
            for element in self.data:
                if element[0] == 1:
                    self.heads += 1
                elif element[0] == 0:
                    self.tails += 1
            return self.heads, self.tails
                
        def fractions(self):
            total = self.heads + self.tails
            return self.heads / total , self.tails / total 

class Analytics(Research):
    def predict_random(self):
        digit = 3
        random_list = []
        for i in range(digit):
            rand = randint(0,1)
            if rand == 0:
                random_list.append([0, 1])
            else:
                random_list.append([1, 0])
        return random_list
    
    def predict_last(self, random_list):
        return random_list[-1]


        

if __name__=='__main__':
    path = sys.argv[1]
    
    a = Analytics(path)
    data = a.file_reader()
    print(data)

    calc = a.Calculations(data)
    heads, tails = calc.counts()
    frac = calc.fractions()

    print(heads, tails)
    print(frac)

    random_list = a.predict_random()
    print(random_list)
    print(a.predict_last(random_list))




    
