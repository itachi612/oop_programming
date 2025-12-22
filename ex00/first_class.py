def main():
    
    class Must_Read:
        file = 'data.csv'

        with open(file, 'r') as f:
            print(f.read())

if __name__ == '__main__':
    main()