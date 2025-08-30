#Condicional simple
x = 1
if x > 5:
    print("x es mayor que 5")

#Condicional compuesto
y = 1 
if y > 5:
    print("y es mayor que 5")
else:
    print("y es menor o igual que 5")

#Condicionales anidados
z = 3
if z > 5:
    print("z es mayor que 5")
elif z == 5:
    print("z es igual a 5")
else:
    print("z es menor que 5")

#Condicionales con operadores lógicos
a = 3
if a > 0 and a < 5:
    print("a es mayor que 0 y menor que 5") 
if a > 0 or a > 5:
    print("a es mayor que 0 o mayor que 5")
if not(a > 5):
    print("a no es mayor que 5")

#Ejemplos
# Se leen dos números
number1 = int(input("Ingresa el primer número: "))
number2 = int(input("Ingresa el segundo número: "))
 
# Elige el número más grande
if number1 > number2:
    larger_number = number1
else:
    larger_number = number2
 
# Imprime el resultado
print("El número más grande es:", larger_number)
