def CrearTableroVacio():
    tablero = [0,1,2,3,4,5,6,7]
    tablero[0] = ["", "", "", "", "", "", "", ""]
    tablero[1] = ["", "", "", "", "", "", "", ""]
    tablero[2] = ["", "", "", "", "", "", "", ""]
    tablero[3] = ["", "", "", "", "", "", "", ""]
    tablero[4] = ["", "", "", "", "", "", "", ""]
    tablero[5] = ["", "", "", "", "", "", "", ""]
    tablero[6] = ["", "", "", "", "", "", "", ""]
    tablero[7] = ["", "", "", "", "", "", "", ""]

    return tablero

def mostrar_tablero(matriz):
   
    letras = "ABCDEFGH"
    print("    1   2   3   4   5   6   7   8") # Encabezado de números
    print("  +---+---+---+---+---+---+---+---+")
    
    for i in range(len(matriz)):              # este ciclo es para imprimir el tablero y sumarle el formato a la hora de mostrarlo en la terminal pero no van a ser parte de la matriz, solo es visual.
        fila = (letras[i] + " | ")
        for elemento in matriz[i]:
            fila += (elemento +  " | ")
        
        print(fila)
        print("  +---+---+---+---+---+---+---+---+")