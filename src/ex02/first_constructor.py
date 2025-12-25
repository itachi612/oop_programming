import sys
import os

class Research:
    def __init__(self, path):
        self.path = path
    
    def __check_file(self):
        if not os.path.exists(self.path):
            raise FileNotFoundError('Файл не найден.')
    
    def __check_head(self, file):
        check = (file.readline()).strip().split(',')
        if len(check) != 2 or check[0].isdigit():
            raise ValueError('Не правильный формат заголовка')
        return check
    
    def __check_values(self, file):
        lines = file.readlines()
        for line in lines:
            raw = line.strip().split(',')
            if not (raw in [['0', '1'], ['1', '0']]):
                raise ValueError('Не правильный формат значений') 
        
    def file_reader(self):
        try:
            self.__check_file()
            with open(self.path, 'r') as f:
                self.__check_head(f)
                self.__check_values(f)
                f.seek(0)
                return f.read()
        except ValueError as e:
            print(e)

def main(path):
    r = Research(path)
    print(r.file_reader())
    

if __name__ == '__main__':
    main(sys.argv[1])

    
