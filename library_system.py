from tabulate import tabulate
import json

import tkinter as tk
from tkinter import messagebox


window = tk.Tk()
window.title("Library Management System")
window.geometry("350x250")

class Library:
    def __init__(self,name):
        self.name = name;
        self.books = []
        self.borrowed_books = []
        self.book_ISBN = []
        self.file_name = 'books.json'
        
    def __str__(self):
        return f'{self.name} {self.books}'
    
    def add_book(self,title,ISBN,qty):
        book = {
            'title': title,
            'ISBN': ISBN,
            'qty': qty,
        }
        self.book_ISBN.append(ISBN)
     
        for i in self.books:
            if ISBN in i['ISBN'] and i['title'] != title:
                book = {}
                
                
            if ISBN in i['ISBN'] and i['title'] == title:
                i['qty'] += qty
                book = {}
                
            
                
                    
        if not book:
            print('cant add empty book')
            
        else:
            self.books.append(book)
    def update_book(self,ISBN) :
        found = False
        for i in self.books:
            
            if ISBN in i['ISBN']:
                print('ISBN found! ')
                print('Enter update details: ')
                title = input('Enter new  title: ')
                new_ISBN = input('Enter new ISBN: ')
                qty = input('Enter new quatity: ')
                
                i['ISBN'] = new_ISBN
                i['title'] = title
                i['qty'] = qty
                
               
                found = True
                
                
        if found == True:
            print(f'book {ISBN} found')
            print(f'Book {ISBN} successfully Updated! ')
            
        else:
            print('Book not found')
            
            
                
                
                
            if ISBN not in i['ISBN']:
                return 'Book not found!'
                
        
    
    def delete(self,ISBN):
        found = False
        for i in self.books:
            if ISBN == i['ISBN']:
                found = True
                self.books.remove(i)
            
                
        if found == True:
            print(f'Book {ISBN} found!')
            print('Deleted sucessfully!')
            
        else:
            print(f'Book {ISBN} Not found')
            print('delete unsucessfull')
       
    def borrow(self,ISBN_number):
            copies = int(input('Enter number of copies To borrow: '))
            id = input('Enter ID: ')
            found = False
            for i in self.books:
                if ISBN_number == i['ISBN']:
                    if copies <= i['qty']:
                        found = True
                        i['qty'] -= copies
                        if i['qty'] == 0:
                            i['qty'] = 'Borrowed zero remainig'
                            
                        book_out = {
                            'id': id,
                            'b_title': i['title'],
                            'b_ISBN': i['ISBN'],
                            'b_copies': copies
                        }
                            
                        self.borrowed_books.append(book_out)
                        
                    else:
                        print('There are few copies remainin in store! ')
                    
                    
                    
            if found == True:
                print(f'Book {ISBN_number} found \n Borrow sucessfully!')
                print('=============================')
                print('          Borrowed           ')
                print(f'    ID: {id}                ')
                print(f'  Title: {title}            ')
                print(f'ISBN number: {ISBN_number}         ')
                print(f'  Copies:  {copies}         ')
                
            else :
                print(f'Book {ISBN_number} not found')
                print('Borrow unsuccessfull!')
                
                    
    def return_borrwed(self,ISBN,id):
        for i in self.borrowed_books:
            if ISBN == i['b_ISBN'] and id == i['id']:
                
                for j in self.books:
                    if ISBN == j['ISBN']:
                        # j['qty'] += i['b_copies']
                        print(f'Quantity : {j['qty']} copies: {i['b_copies']} ')
                        j['qty'] += i['b_copies']
                        self.borrowed_books.remove(i)
                
                      
        print('Book Returned sucessfully ')
    def view_books(self):
        print('=================================')
        print('    Library books                ')
       

            
        books_table = tabulate(self.books, headers='keys', tablefmt='grid')
        borrowed_table = tabulate(self.borrowed_books,headers='keys', tablefmt='grid')
        print(books_table)
        
        print('=================================')
        print('      Borrowed Books             ')
        print(borrowed_table)

lib = Library('KYU')    
while True:
    print('===========================')
    print(' Library Management System')
    print('    Select option          ')
    print('1. View Books ')
    print('2. Add Book')
    print('3. Delete Book')
    print('4. Update Book')
    print('5. Borrow Book')
    print('6. Return Book')
    print('7. Exit ')
    
    try:
        choice = int(input('Enter Option : '))
        
        if choice == 1:
            lib.view_books()
            
        elif choice == 2:
            while True:
                ISBN = input('Enter ISBN : ')
                if 4 >= len(ISBN) > 0:
                   
                
                    title= input('Enter title: ')
                    
                    qty = int(input('Enter quantity: '))

                    lib.add_book(title,ISBN,qty)
                   
                   
                    
                else:
                    print('invalid ISBN') 
                    
                option = int(input('Enter 1 to continue and 2 to exit: '))
                if option == 2:
                    break
                
                if option == 1:
                    continue
                
                if option != 1 or option != 2:
                    print('Invalid input')
                    break
                    
                

            
        elif choice == 3:
            ISBN = input('Enter ISBN: ')
            lib.delete(ISBN)           
            
            
        
        elif choice == 4: 
            ISBN = input('Enter book ISBN : ')
            lib.update_book(ISBN)
        
        
        elif choice == 5:
            ISBN_number = input('Enter ISBN number: ')
            
            
            lib.borrow(ISBN_number)
            
        elif choice == 6:
            ISBN = input('Enter ISBN number: ')
            id = input('Enter id: ')
            
            lib.return_borrwed(ISBN,id)
        elif choice == 7:
            print('Program Closed')
            break
        

        
        else:
            print('Invalid Choice') 

    except Exception as e:
        print('Invalid input')
        print(f'Error {e}')
                
        
