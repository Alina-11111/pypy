
str_list = ['rrr', 'FF', 'ddd']


def main():

    new_str = [f'{i} - {val}' for i, val in enumerate (str_list)]
    print(new_str)
    
    
if __name__ == '__main__':
    main()