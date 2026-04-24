import sys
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

        def counts(self, data):
            heads = 0
            tails = 0

            for element in data:
                if element[0] == 1:
                    heads += 1
                elif element[0] == 0:
                    tails += 1
            return heads, tails
                
        def fractions(self, heads, tails):
            total = heads + tails
            return heads / total , tails / total 


def main(path):   
    try:  
        r = Research(path)
        data = r.file_reader()

        calc = Research.Calculations()
        heads, tails = calc.counts(data)
        frac = calc.fractions(heads, tails)

        print(data)
        print(heads, tails)
        print(round(frac[0], 5), round(frac[1], 5))

    except Exception as e:
            print(e)


if __name__ == '__main__':
    main(sys.argv[1])
    
    






            
     
