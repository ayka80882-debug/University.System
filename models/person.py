class Person:
    def __init__(self , name , surname , age):
        self.name = name
        self.surname =surname
        self.__age = age

    def __str__(self):
        return f"Name: {self.name}\nSurname: {self.surname}\nAge: {self.__age}"