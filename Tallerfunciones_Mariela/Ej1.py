import os
os.system("cls")

def convertir_temperatura (celsius):
    fahrenheit = (celsius * 9/5) + 32
    Kelvin = celsius + 273.15
    return fahrenheit, Kelvin


temp_celsius = float(input("Ingrese la temperatura en grados Celsius: "))
temp_fahrenheit, temp_kelvin = convertir_temperatura(temp_celsius)

print(f"Temperatura en Fahrenheit: {temp_fahrenheit:.2f} °F")
print(f"Temperatura en Kelvin: {temp_kelvin:.2f} K")