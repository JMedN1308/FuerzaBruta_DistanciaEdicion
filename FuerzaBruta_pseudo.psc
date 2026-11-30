Algoritmo DistanciaEdicionFuerzaBruta
    Definir cadena1, cadena2 Como cadena
    Definir resultado Como Entero

    Escribir "Ingrese la primera cadena:"
    Leer cadena1

    Escribir "Ingrese la segunda cadena:"
    Leer cadena2

    resultado <- EdicionFuerzaBruta(
        cadena1, 
        cadena2, 
        Longitud(cadena1), 
        Longitud(cadena2))
    
    Escribir "Cadena1: ", cadena1
    Escribir "Cadena2: ", cadena2
    Escribir "La distancia de edición es: ", resultado
FinAlgoritmo


Funcion distancia <- EdicionFuerzaBruta(cadena1, cadena2, i, j)
    Definir costo Como Entero
    Definir eliminacion Como Entero
    Definir insercion Como Entero
    Definir reemplazo Como Entero

    Si i = 0 Entonces
        distancia <- j
    SiNo 
        Si j = 0 Entonces
            distancia <- i
        SiNo
            Si Subcadena(cadena1, i - 1, i - 1) = Subcadena(cadena2, j - 1, j - 1) Entonces
                costo <- 0
            SiNo
                costo <- 1
            FinSi
            eliminacion <- EdicionFuerzaBruta(cadena1, cadena2, i - 1, j) + 1 
            insercion <- EdicionFuerzaBruta(cadena1, cadena2, i, j - 1) + 1
            reemplazo<- EdicionFuerzaBruta(cadena1, cadena2, i - 1, j - 1) + costo
            distancia <- eliminacion
            Si insercion < distancia Entonces
                distancia <- insercion
            FinSi
            Si reemplazo < distancia Entonces
                distancia <- reemplazo
            FinSi
        FinSi
    FinSi
FinFuncion