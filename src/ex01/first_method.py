class Research:        
        def file_reader(self):
            with open('../ex00/data.csv') as f:
                return f.read()


if __name__=='__main__':
    r = Research()
    print(r.file_reader())