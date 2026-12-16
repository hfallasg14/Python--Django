"""
edad = int (input("Ingrese su edad"))
if edad >= 65:
    print("Eres Adulto mayor")
    print("Dentro del if")
elif edad >= 18:
    print("Eres mayor de edad.")
    print("Dentro del if")
else:
    print("Eres menor de edad.")
    print("Dentro del if")  
print("Fuera del if.")


for contador in range(6):
    print(contador)

print("--------------------------------")


#Indico inicio y final
for contador in range(1,6):
    print(contador)
    print("Segundo for")

#Indico inicio, final y contador
for contador in range(12,1,-6):
    print(contador)


numero = int(input("ingrese un numero"))
for contador in range(1,numero+1):
        print(contador)


numero = int(input("ingrese un numero"))

while numero >=10:
        print(numero)
        #numero = numero -1
        numero -=1


numero = int(input("ingrese un numero"))

if(numero <= 0):
        print("Ingrese un numero mayor a 0")
else:
    print("Tablas de multiplicar del numero", numero)
    for n in range (1,11):
        resultado = numero * n
        print (numero, "x",n,"=", resultado)

"""
