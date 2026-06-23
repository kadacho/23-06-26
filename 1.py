# poner una propiedad más en cada pintura
# el nuevo key es cantidad
# al ingresar una pintura nueva, la cantidad es 0
#
#crear una funcion para validar la cantidad de pinturas
#si la cantidad es menor a 20 mostrar a "stock critico"
# y le agregará 15 unidades
# en caso contrario, mostrará "stock razonable"
pinturas=[
    {"color": "verde", "capacidad": 1500, "formato": "tarro", "cantidad":1}, #0
    {"color": "azul", "capacidad": 1500, "formato": "tarro", "cantidad":1}, #1
    {"color": "blanco", "capacidad": 3500, "formato": "tinaja", "cantidad":1}, #2
    {"color": "purpura", "capacidad": 500, "formato": "bolsa", "cantidad":1}, #3
]
def validarPinturas():
    mostrarPinturas()
    print("--- Antes ---")
    for i in range(len(pinturas)):
        if pinturas[i]["cantidad"]<=20:
            pinturas[i]["cantidad"]+=15
            print(f"Stock crítico del color {pinturas[i]["color"]}, 15 unidades agregadas, ahora hay {pinturas[i]["cantidad"]} unidades")
        else:
            print(f"Stock razonable del color {pinturas[i]["color"]}, hay {pinturas[i]["cantidad"]} unidades")
    print("--- Después ---")
    mostrarPinturas()
    x=input(" ")  

def mostrarPinturas():
    if len(pinturas)<1:
        print("no hay pinturas para mostrar")
    else:
        c=1
        for p in pinturas:
            print(f"{c}.- {p}")
            c+=1
def quitarPintura():
    mostrarPinturas()
    ele=int(input("Que pintura va a eliminar?: "))
    pinturas.pop(ele-1)
def agregarPintura():
    color=input("Que color será?: ")
    capacidad=int(input("Que capacidad será?: "))
    formato=input("Que formato será?: ")
    pinturas.append({"color": color, "capacidad":capacidad, "formato": formato, "cantidad":0})
def actualizarPintura():
    mostrarPinturas()
    ele=int(input("Que pintura va a actualizar?: "))
    print("1.- Color")
    print("2.- Capacidad")
    print("3.- Formato")
    dato=int(input("Que dato de la pintura va a actualizar?: "))
    nuevoValor=input
    if dato==1:
        nuevoValor=input("Ingrese el nuevo color")
        pinturas[ele-1]["color"]=nuevoValor
    elif dato==2:
        nuevoValor=int(input("Ingrese la nueva capaciadad"))
        pinturas[ele-1]["capacidad"]=nuevoValor
    elif dato==3:
        nuevoValor=input("Ingrese el nuevo formato")
        pinturas[ele-1]["formato"]=nuevoValor
    else:
        print("Dato invalido")
def mayorCap(lista):
    listaCapacidad=[]
    for p in lista:
        listaCapacidad.append(p["capacidad"])

    return max(listaCapacidad)

def menuPinturas():    
    while True:
        try:
            print("-"*60)
            print("1.- Agregar Pintura")
            print("2.- Quitar Pintura")
            print("3.- Actualizar Pintura")
            print("4.- Mostrar Pinturas")
            print("5.- Mostrar mayor capacidad")
            print("6.- Validar stock")
            print("9.- Salir")
            op=int(input("Seleccione una opcion: "))
            match op:
                case 1:
                    agregarPintura()
                case 2:
                    quitarPintura()
                case 3:
                    actualizarPintura()
                case 4:
                    mostrarPinturas()  
                case 5:
                    print(f"El recipiente con mayor capacidad tine : {mayorCap(pinturas)}")           
                case 6:
                    validarPinturas()
                case 9:
                    print("Saliendo...")
                    break
                case _:
                    print("Opcion invalida")
        except Exception as e:
            print("error: ", e)
    
menuPinturas()