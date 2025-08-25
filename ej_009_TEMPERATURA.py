#Creado por Danna Henao
#Creado el 24/08/25

#Conversor de temperatura

nombre = input("Ingresa tu nombre: ")
print(f"Bienvenido a nuestro mini juego {nombre}")
print("Ingresa una temperatura en grados celsius")
celsius = float(input("Ingresa tu respuesta: "))

fahrenheit = ((celsius * (9/5)) + 32)
kelvin = (celsius + 273.15)

print(f"Cuando la temperatura en celsius {celsius}")
print(f"Su temperatura en Fahrenheit es {fahrenheit} y en grados kelvin {kelvin}")