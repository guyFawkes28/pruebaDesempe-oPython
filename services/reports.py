from tabulate import tabulate #TABULATE LIBRERIA GENERADORA DE TABLAS
import models.data as db

#ACA TENEMOS FUNCION TOP 3
#SE ENCARGARA DE TRAER LOS 3 LIBROS MAS VENDIDOS 
def top3():
    #VARIABLE QUE ALMACENA LA LISTA VENTAS
    top3Books=db.sales

    if not top3Books:
        print("No sales recorded")
        return
    
    #DICCIONARIO VACIO PARA AGREGAR LO RECORRIDO MAS ABAJO SE ENTENDERA
    count={}

    #ITERAMOS EN TOP3BOOKS POR QUE EN ESO POR QUE ES LA VARIABLE QUE ALMACENA NUESTRA LISTA VENTAS MIRA LINEA 8
    for x in top3Books:
        book=x.get("book","")
        quantity=x.get("quantity",0)
        count[book]=count.get(book,0)+quantity
    
    #ACA USAMOS UNA FUNCION LAMBDA , SORTED PARA QUE NOS ORGANICE , Y LUEGO EN LAMBDA PONEMOS QUE HAGA REVERSE OSEA
    #QUE PONGA DE ATRAS HACIA ADELNATE D EPRIMERAS EL LIBRO Y CANTIDAD MAS VENDIDO Y ASI CONSECUTIVAMENTE
    top3=sorted(count.items(),key=lambda x:x[1],reverse=True)[:3]

    tabla=[]

    for books,cant in top3:
        tabla.append([books,cant])
        
    print(tabulate(tabla,headers=["BOOK","QUANTITY SOLD"],tablefmt="grid"))

def salesByAuthor():
    #VARIABLE QUE ALMACENA LA LISTA VENTAS
    salesByAuthor=db.sales

    if not salesByAuthor:
        print("No sales recorded")
        return
    
    count={}
 #ITERAMOS EN TOP3BOOKS POR QUE EN ESO POR QUE ES LA VARIABLE QUE ALMACENA NUESTRA LISTA VENTAS MIRA LINEA 36
    for x in salesByAuthor:
        author=x.get("author","unknown")
        quantity=x.get("quantity",0)
        count[author]=count.get(author,0)+quantity
    
    #ACA USAMOS UNA FUNCION LAMBDA , SORTED PARA QUE NOS ORGANICE , Y LUEGO EN LAMBDA PONEMOS QUE HAGA REVERSE OSEA
    #QUE PONGA DE ATRAS HACIA ADELANTE DE PRIMERAS EL AUTOR Y CANTIDAD MAS VENDIDO Y ASI CONSECUTIVAMENTE
    order=sorted(count.items(),key=lambda x:x[1],reverse=True)[:3]
    
    tabla=[]
    
    for auth,cant in order:
        tabla.append([auth,cant])
    print(tabulate(tabla,headers=["AUTHOR","QUANTITY SOLD"],tablefmt="grid"))





