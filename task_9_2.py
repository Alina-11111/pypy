def main():
    new_k = lambda **kwargs: {k*2:val for k, val in kwargs.items()}
    print(new_k(rrr=5, FF = 6, ddd = 7))

if __name__ == '__main__':
    main()