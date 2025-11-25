from services.inventory import registerBook,showInventory,updateInventory,deleteInventory,updateJson
from services.sales import generateSale,showSales
from services.reports import top3,salesByAuthor

#USAMOS UN MENU BASICO DONDE SE VA MOSTRAR LAS OPCIONES Y YA EL USUARIO DECIDE CUAL TOMAR , EL MATCH 
#SE ENCARGARA DE DISTRIBUIR LA LOGICA
def menu():
    #CONSTATE VERDADERA PARA EL TRUE BUENAS PRACTICAS PATRA EVITAR EL WHILE TRUE
    #CAMBIA SU ESTADO EN LA OPCION 0 CASE 0/ CAMBIA A FALSE Y SE CIERRA EL PROGRAMA
    const=True
    while const:
        print("---"*15)
        print("** LIBRARY NATIONAL **")
        print("---"*15)
        print("1)Register book\n2)Show Inventory\n" 
        "3)Update Book\n4)Delete Book\n5)Generate Sales\n" 
        "6)Show Sales\n7)Top 3 best-selling Books\n" 
        "8)Total Sales By Author\n9)UPDATE JSON\n0)EXIT")

        option=input("Entry Option-->")

        match option:
            case "1":
                registerBook()
            case "2":
                showInventory()
            case "3":
                updateInventory()
            case "4":
                deleteInventory()
            case "5":
              generateSale()
            case "6":
                showSales()
            case "7":
                top3()
            case "8":
                salesByAuthor()
            case "9":
                updateJson()
            case "0":
             const=False

            case _:
                print("Invalid Option")


    
