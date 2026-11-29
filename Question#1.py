# Task 1: Temperature Converter
# Topics: Basics, Conditions & Functions
# Write convert_temperature(value, unit) to convert Celsius to Fahrenheit or Fahrenheit to Celsius. Return
# the converted value. Ask the user for a temperature and unit, call the function, and display the result.

temperature=int(input("Enter Temperature: "))
unit=input("Enter Unit (C for celsius and F for fahrenhit:  )").upper()

def temperature_converter(value,unit):
    if(unit=="C"):
        return (value*9/5)+32
    elif(unit=="F"):
        return(value-32)*5/9
    else:
        print("Invalid Unit, Enter C or F for convert temperature")

result=temperature_converter(temperature,unit)

print(result)