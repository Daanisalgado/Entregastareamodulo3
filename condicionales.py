#ejercicio 1

edad= int(input("Escribe tu edad"))

if edad >= 18:
    print("Eres mayor de edad")

else:
    print("Eres menor de edad")

#Ejercicio 2
nota= float(input("Escribe tu nota de 1 al 7:"))

if nota == 7:
    print("Excelente")

elif nota >=6 and nota <=6.9:
    print("Muy bien")

elif nota >=5 and nota <=5.9:
    print("Bien")

elif nota >=4 and nota <=4.9:
    print("Suficiente")

elif nota <=3.9:
    print("Insuficiente")

else:
    print("Numero fuera de rango") 

#Ejercicio 3

numero= int(input("Escribe un numero"))


if numero >= 0:
    if numero == 0:
        print("Es cero")
    else:
        print("Numero positivo")
else:
    print("Numero negativo")

# Ejercicio 4

numero= int(input("Escribe un numero del 1 al 100"))

if numero == 1 or numero ==100:
    print("Estas en un limite permitido")

elif numero >= 2 and numero <=99:
    print("Dentro del rango")

else:
    print("Fuera del rango")