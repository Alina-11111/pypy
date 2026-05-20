def decorator_list(func):
    def wrapper(lst):
        uneven_num = list(filter(lambda x:x%2 !=0, lst)) 
        return func(uneven_num)
        
    return wrapper
 
@decorator_list
def number(lst):
    return lst

def main():

    print(number([1,2,3,4,5,6,7,8]))

if __name__ == '__main__':
    main()