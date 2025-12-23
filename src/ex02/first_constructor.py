import sys
import os

class Research:
    def __init__(self, path):
        self.path = path
    
    def file_reader(self):
        with open(self.path, 'r') as f:
            return f.read()

if __name__ == '__main__':
    path = sys.argv[1]
    r = Research(path)
    try:
        print(r.file_reader())
    except FileNotFoundError:
        print('Такого файла нет.')

    
