#FUNCION QUE VALIDA QUE NO INGRESEN LETRAS , NI NUMEROS NEGATIVOS NI TAMPOCO EL NUMERO 0 
#LO USAMOS CUANDO PEDIMOS PRECIOS Y STOCK
def validator(data):
    dat=input(data)
    while not dat.isnumeric() or int(dat)<=0:
        print("Invalid data not leters not 0")
        dat=input(data)
    return int(dat)