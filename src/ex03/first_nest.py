import sys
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





if __name__ == '__main__':
    
    path = sys.argv[1]        
    r = Research(path)
    data = r.file_reader()


    calc = Research.Calculations()
    heads, tails = calc.counts(data)
    frac = calc.fractions(heads, tails)

    print(data)
    print(heads, tails)
    print(round(frac[0], 4), round(frac[1], 4))
    






            
     
