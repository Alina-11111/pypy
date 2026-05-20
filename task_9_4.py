def decorator_arg(func):
    def wrapper(*args, **kwargs):
         
        return func(*args[::-1], **kwargs)
        
    return wrapper

#Например
@decorator_arg
def num(a,b):
    return a-b

def main():
    print(num(1, 6))
    

if __name__ == '__main__':
    main()