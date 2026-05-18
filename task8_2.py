def palindrom(word):
    
    return word[::] == word[::-1]

list_word = ['кот', 'слово', 'довод' ]

def main():
    for i in list_word:
        if palindrom(i):
            print(f'{i} - палиндром')
        else:
            print(f'{i} - не палиндром')

if __name__ == '__main__':
    main()


#def palindrom(word):
    
    #if word[::] == word[::-1]:
    #    print('Палиндром')
    #else:
    #    print('Не палиндром')
    

#list_word = ['кот', 'слово', 'довод' ]



#def main():
    #for i in list_word:
        #print(palindrom(i))
    
    
#if __name__ == '__main__':
    #main()