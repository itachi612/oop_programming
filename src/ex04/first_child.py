import sys
from random import randint
import os

class Research():
    def __init__(self, path):
        self.path = path
    
    def __check_file(self):
        if not os.path.exists(self.path):
            raise FileNotFoundError('Файл не найден.')
    
    def __check_head(self, file):
        check = (file.readline()).strip().split(',')
        if len(check) != 2 or check[0].isdigit() or check[1].isdigit():
            raise ValueError('Не правильный формат заголовка')
    
    def __check_values(self, file):
        lines = file.readlines()
        l = []
        for line in lines:
            raw = line.strip().split(',')
            if not (raw in [['0', '1'], ['1', '0']]):
                raise ValueError('Не правильный формат значений')
            l.append([int(raw[0]), int(raw[1])])
        return l
    

    def file_reader(self, has_header = True):
        
        self.__check_file()

        with open(self.path, 'r') as f:
            if has_header:
                self.__check_head(f)

            return self.__check_values(f)
    
    class Calculations:
        def __init__(self, data):
            self.data = data
            self.heads = 0
            self.tails = 0

        def counts(self):
            for elem in self.data:
                if elem[0] == 1:
                    self.heads += 1
                else:
                    self.tails += 1
            return self.heads, self.tails

        def fractions(self):
            total = self.heads + self.tails
            return round(self.heads / total,2), round(self.tails / total,2)

class Analytics(Research.Calculations):
    def predict_random(self, steps):
        random_list = []
        for _ in range(steps):
            
            if randint(0,1):
                random_list.append([1, 0])
            else:
                random_list.append([0, 1])
        return random_list
    
    def predict_last(self):
        return self.data[-1]



def main(path):

    try:
       
        r = Research(path)
        data = r.file_reader()
        print(data)

        
        a = Analytics(data)
        heads, tails = a.counts()
        frac = a.fractions()

        print(heads, tails)
        print(*frac)

        
        random_list = a.predict_random(3)
        print(random_list)
        print(a.predict_last())

    except Exception as e:
        print(e)



if __name__=='__main__':
    main(sys.argv[1])




    
