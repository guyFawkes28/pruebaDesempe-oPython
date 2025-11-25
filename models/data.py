#ACA REALIZAMOS LAS IMPORTACIONES DE LAS LIBRERIAS QUE USAREMOS JSON,OS Y DATETIME
#JSON-> VA SER EL FORMATO EN QUE GUARDAREMOS NUESTROS DATOS PERSISTENTES
#OS-> NOS AYUDA A INTERACTUAR CON SISTEMA OPERATIVO EN ESTE CASO LA VALIDACIONES DE ARCHIVOS EXISTENTES
#DATETIME-> LIBRERIA ENCARGADA DE DARNOS FEHCAS Y FORMATOS DE FECHAS
import json
import os
from datetime import datetime

#ACA TENEMOS UNA VARIABLE QUE ALAMCENA EL NOMBRE DEL ARCHIVO JSON QUE LE PONDREMOS AL CREAR
fileDb="db.json"

#FUNCION ENCARGADA DE GENERAR FECHAS
def date():
    return datetime.now().strftime("%d/%m/%y")

#DATOS PRECARGADOS TIPO JSON EN ESTE CASO 5 LIBROS INICIALES
books= [
    {"id": 1, "title": "El principito", "author": "Antoine de Saint-Exupéry", "category": "Fantasy", "price": 90000, "stock": 15,"date":date()},
    {"id": 2, "title": "Hoy rico , mañana pobre", "author": "Robin J.R", "category": "Motivational", "price": 60000, "stock": 17,"date":date()},
    {"id": 3, "title": "La junta", "author": "R.R Token", "category": "Novela", "price": 120000, "stock": 16},
    {"id": 4, "title": "Historia de colombia", "author": "Diana Uribe", "category": "History", "price": 200000, "stock": 13,"date":date()},
    {"id": 5, "title": "Nacho lee", "author": "Melanio Hernandez", "category": "Study", "price": 50000, "stock": 22,"date":date()}
]

#LISTA DE VENTAS 
sales=[]

#FUNCION ENCARGADA DE GUARDAR LOS DATOS EN NUESTRO JSON
def saveData():

    data={
        "books":books,
        "sales":sales
    }
    try:
        with open(fileDb,"w",encoding="utf-8") as file:
            data= json.dump(data ,file,indent=4,ensure_ascii=False)
        print("Save json")

    except:
        print("Save Error")
    
# ESTA FUNCION ME CARGA MI ARCHIVO JSON 
def loadData():
    global books,sales

    if not os.path.exists(fileDb):
        return
    
    try:
        with open(fileDb,"r",encoding="utf-8") as file:
            data=json.load(file)

            books.clear()
            books.extend(data.get("books",[]))
            
            sales.clear()
            sales.extend(data.get("sales",[]))

        print("load data in db")
    except:
        print("load db error")


#ESTA FUNCION ES LA ENCARGADA DE GENERAR LOS IDS COMO YA TNEMOS 5 IDS EN MEMORIA TOMA EL MAXIMO ID CON MAX Y LE SUMA UNO 
def idGenerate():
    if not books:
        return 1
    try:
        idM=max(x.get("id",0)for x in books)
        return idM +1
    except:
        return len(books)+1