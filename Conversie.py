celsius = input("Introdu temperatura in grade Celsius: ")

celsius = float(celsius)

fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15

print("---------------------------------")
print("In Fahrenheit avem:", fahrenheit, "grade")
print("In Kelvin avem:", kelvin, "grade")
print("---------------------------------")