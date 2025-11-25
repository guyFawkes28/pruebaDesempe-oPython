from tabulate import tabulate
from utils.validations import validator
import models.data as db
from models.data import date
from services.inventory import showInventory

#FUNCION QUE GENERA UNA VENTA
def generateSale():
    print("---"*15)
    print("** MODULE GENERATE SALES **")
    print("---"*15)
    #ACA ME MUESTRA QUE LIBROS HAY PARA SABER CUAL COMPRAR
    print("These are the books we have****")
    showInventory()

    bookSale=input("Enter Book You Whishes Buy-->").capitalize()
    for x in db.books:
        if x.get("title")==bookSale:
            print("---"*15)
            print("yes we have this book")
            print(f"Available quantity {x["stock"]}")
            print("---"*15)

            quantity=validator("Enter Quiantity You WHishes Buy--> ")
            #CONDICIONAL PARA QUE VALIDE QUE LA CANTIDAD QUE QUIEREN LLEVARSE NO SEA MAYOR A LO QUE HAY EN STOCK
            if quantity>x["stock"]:
                print("There are not that many books")
                return
            #SOLICITAMOS DATO BASICO DE CLIENTE NOMBRE
            nameCustomer=input("Enter your name-->")
            #REALIZAMOS OPERACION DE TOTAL
            total=x["price"]*quantity
            x["stock"] -= quantity

            #GUARDAMOS LA VENTA EN LA LISTA
            db.sales.append({
                "customer":nameCustomer,
                "book":bookSale,
                "author":x["author"],
                "category":x["category"],
                "price":x["price"],
                "quantity":quantity,
                "total":total,
                "date":date()
            })
            db.saveData()
            return
    print("book not found")

#FUNCION ENCARGADA DE MOSTRAR TODAS LAS VENTAS REALIZADAS HISTORICAMENTE
def showSales():
    print("---"*15)
    print("** MODULE SHOW SALES **")

    if not db.sales:
        print("No sales recorded")
        return
    tabla=[]

    for x in db.sales:
      
        tabla.append([
            x.get("customer",""),
            x.get("book",""),
            x.get("author",""),
            x.get("quantity",""),
            x.get("total",""),
            x.get("date","")

        ])
    print(tabulate(tabla,headers=["customer","book","author","quantity","total","date"],tablefmt="grid"))

    


