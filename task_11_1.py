class Book:
    def __init__(self, author, tittle, page, price):
        self.__author = author
        self.__tittle = tittle
        self.__page = page
        self.__price = price

    @property
    def author (self):
        return self.__author
    
    @author.setter
    def author(self, new_author):
        self.__author = new_author

    @property
    def tittle(self):
        return self.__tittle
    
    @tittle.setter
    def tittle (self, new_tittle):
        self.__tittle = new_tittle

    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self, new_price):
        self.__price = new_price

    @property
    def page(self):
        return self.__page

    def price_down(self):
        if self.page < 300:
            self.price -=20

    def inform_book(self):
        print(f'Автор: {self.author}')
        print(f'Название: {self.tittle}')
        print(f'Количество страниц: {self.page}')
        print(f'Цена: {self.price}')


class Kids_book(Book):
    pass
    
class Horror_book(Book):
    pass

class Text_book (Book):
    def price_up(self):
        if self.page >500:
            self.price +=15
        
class Fiction_book(Book):
    pass

class Science_Book(Book):
    pass

f_book = Fiction_book('Ф.М.Достоевский', 'Идиот', 250, 2800)
f_book.inform_book()
f_book.price_down()
print(f_book.price)
    




