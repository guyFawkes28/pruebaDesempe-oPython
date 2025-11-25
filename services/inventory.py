#IMPORTAMOS LIBRERIAS TABULATE(PARA TABLAS)COLORAMA(PARA COLORES)
from tabulate import tabulate
from colorama import *
from utils.validations import validator
from models.data import books,idGenerate,date,saveData

#INICIALIZADOR DE COLORAMA METODO INIT PARA LUEGO RESTABLECER O REINICAR LOS COLORES LUEGO DE QUE IMPRIMA
init(autoreset=True)

#FUNCION ENCARGADA DE REGISTRAR UN NUEVO LIBRO
def registerBook():
    print("---"*15)
    print("** MODULE REGISTER BOOK **")
    id=idGenerate()
    titleBook=input("Enter Title Of The Book-->")
    authorBook=input("Enter Author Of The Book-->")
    category=input("Enter Category Of The Book-->")
    priceBook=validator("Enter Price Of The Book-->")
    stockBooks=validator("Enter Quantity Of The Books-->")

    #ACA AGREGAGOMOS A LA LISTA BOOKS LO CAPTURADO EN LOS ANTERIORES INPUTS
    books.append({
        "id":id,
        "title":titleBook,
        "author":authorBook,
        "category":category,
        "price":priceBook,
        "stock":stockBooks,
        "date":date()
    })
    #LUEGO DE GUARDAR EN LA LISTA LLAMAMOS SAVEDATA LA QUE SE ENCARGA DE GUARDARLO EN FORMATO JSON
    saveData()
    print("---"*15)
    print(f"Book Save with id ->{id}")

#FUNCION PARA VER EL INVENTARIO
def showInventory():
    print("---"*15)
    print("** MODULE SHOW INVENTORY **")

    if not books:
        print("There are no books in the inventory")
        return
    
    #TABLA ES UNA LISTA VACIA QUE LUEGO ALMACENARA UNO DATOS MAS ABAJO
    tabla=[]

    #ITERO EN MI LISTA LIBROS 
    for info in books:
        #A ESTA VARIABLE LE DOY EL VALOR QUE ME TRAIGA INFO EN LA LLAVE STOCK
        stockLow=info["stock"]

        #A ESTA VARIABLE LE PASO METODOS DE COLORAMA PARA PONER EL COLOR ROJO 
        # SI EL STOCK ES MENOR O IGUAL A 0 CON SUS CONDICINALES
        colorStock=(f"{Fore.RED}{stockLow}{Style.RESET_ALL}"
                  if stockLow<=6
                  else
                  str(stockLow)
                  )
        #ACA APLICO LO MISMO YA QUE QUIERO DAR UN AVISO EN COLOR ROJO TAMBIEN DICIENDO QUE HAY POCAS COPIAS DEL LIBRO
        #Y SI ES MENOR O IGUAL A 6 PARA PINTAR EN ROJO TANTO EL STOCK Y EL MENSAJE EN AVISO
        alert=(f"{Fore.RED} few copies of this book {Style.RESET_ALL}"
               if stockLow <=6
               else
               "" 
               )
        #ACA EN TABLA AGREGAMOS LO RECORRIDO O ITERADO ANTERIORMENTE
        tabla.append([
            info["id"],
            info["title"],
            info["author"],
            info["category"],
            info["price"],
            colorStock,
            alert
        ])

    print(tabulate(tabla,headers=["ID","TITLE","AUTHOR","CATEGORY","PRICE","STOCK","ALERT"],tablefmt="grid"))

#FUNCION DE ACTUALIZAR INVENTARIO ACTUALIZA BUSCANDO EL LIBRO POR ID Y ACTUALIZA PRECIO Y STOCK
def updateInventory():
    print("---"*15)
    print("**MODULE UPDATE INVENTORY **")
    print("This is what there is")
    showInventory()


    if not books:
        print("There are no books in the inventory")
        return
    print("ENTER THE (ID) OF THE BOOK TO UPDATE")
    updateBook=validator("Enter ID-->")

    for info in books:
        if info.get("id")==updateBook:
            info["price"]=validator("Enter New Price-->")
            info["stock"]=validator("Enter New Quantity-->")
            info["date"]=date()
            saveData
            print("---"*15)
            print("DATA UPDATE****")
            showInventory()
            return
    print("---"*15)
    print("There is no book with that ID")
    
#ACA ELIMANOS EL LIBRO POR MEDIO DE SU ID Y LUEGO MUESTRA EL IMVENTARIO PARA VERIFICAR QUE SI SE ELIMINO
def deleteInventory():
    print("---"*15)
    print("** MODULE DELETE BOOKS**")
    print("This is what there is")
    showInventory()
    if not books:
        print("There are no books in the inventory")
        return
    print("ENTER THE (ID) OF THE BOOK TO DELETE")
    deleteBook=validator("Enter ID-->")

    for info in books:
        if info.get("id")==deleteBook:
            books.remove(info)
            showInventory()
            print("DATA DELETE")
            return
    print("---"*15)
    print("There is no book with that ID")

#FUNCION ENCARGADA DE ACTUALIZAR EL JSON ME GUSTA POR TEMAS DE SEGURIDAD O POSIBLES FALLOS
def updateJson():
    saveData()



    
