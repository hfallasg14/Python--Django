'''
frutas = ["Sandia", "Banano", "Fresa"]
print("Primer print", frutas)
frutas.append("Manzana")
frutas.append("Uva")
print("Segundo print", frutas)
#frutas.remove("Banano")
frutas.remove(frutas[1])
print("Tercer print", frutas)
print("Elemento 3", frutas[2] )

#para recorrer listas FOR IN
for fruta in frutas:
    print("FRUTAS:", fruta)
'''


#TUPLAS
'''
colores = ("rojo,""azul", "blanco")
colores[0] = "morado"
print (colores)
#no procede por ser tupla, esta es inmutable
'''

#DICCIONARIO
'''
persona1 = {
    "nombre" : "Heylin",
    "edad": 37,
    "ciudad": "Alajuelita",
    "profesion": "Analista"
}

persona1["estado civil"] ="Casada"
#borrar un valor de diccionario 
#del persona["ciudad"]


print(persona1)
print("Nombre del Cliente:", persona1["nombre"])
print("Eddad del cliente:", persona1["edad"] )
print("Domicilio del cliente:", persona1["ciudad"])
print("Estado Civil:", persona1["estado civil"])

persona2 = {
    "nombre" : "German",
    "edad": 48,
    "ciudad": "Alajuelita",
    "profesion": "Ingeniero"
}
persona2["estado civil"] ="Casada"
personas = [persona1, persona2]
print(personas)
'''


#Funciones

#numero = 10 #esto es una variable global (fuera de la Fx)

def saludar(nombre):
    print("Hola, como estas", nombre)

saludar("Mariana")
saludar("Glory")


def suma(num1, num2):
    resultado = num1+num2
    return resultado

num1 = int(input("Ingrese un numero"))
num2 = int(input("Ingrese un numero"))

resultadoSuma = suma(num1,num2)
print(resultadoSuma)

