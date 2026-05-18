def fact2(n):
    f = 1
    for i in range(n,0,-2):
        f *=i
    #print (f)
    return f

numb = [1, 6, 7 ,9, 12]



def main():
    for i in numb:
        print(f'{i}!! = {fact2(i)}')
    
    
if __name__ == '__main__':
    main()