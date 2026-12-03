employee_Name = input('¿Cual es tu Nombre? ')
while True:
    try:
        regular_Hours = float(input('¿Cuantas horas regulares trabajaste este mes? '))
        if regular_Hours > 0:
            break
        print('Favor colocar numeros mayor a 0')
    except ValueError:
        print('Entrada no valida. Escribe un numero mayor a 0.')
while True:
    try:
        hourly_Rate = float(input('¿Cuanto ganas por hora? '))
        if hourly_Rate > 0:
            break
        print('Favor colocar numeros mayor a 0')
    except ValueError:
        print('Entrada no valida. Escribe un numero mayor a 0.')


while True:
    extra_Hours_Validation = input('¿Trabajaste horas extra? ')
    extra_Hours_Normalized = extra_Hours_Validation.upper().strip()
    if extra_Hours_Normalized in ('SI', 'NO'):
        break
    print('Favor escribir "Si" o "No".')

extra_Hours_Amount = 0.0
if extra_Hours_Normalized == 'SI':
    while True:
        try:
            extra_Hours_Amount = float(input('¿Cuantas horas extras trabajaste? '))
            if extra_Hours_Amount > 0:
                break
            print('Favor colocar numeros mayor a 0')
        except ValueError:
            print('Entrada no valida. Escribe un numero mayor a 0.')


while True:
    night_Hours_Validation = input('¿Trabajaste horas nocturnas? (Horas por encima de las 9:00 PM) ')
    night_Hours_Normalized = night_Hours_Validation.upper().strip()
    if night_Hours_Normalized in ('SI', 'NO'):
        break
    print('Favor escribir "Si" o "No".')

night_Hours_Amount = 0.0
if night_Hours_Normalized == 'SI':
    while True:
        try:
            night_Hours_Amount = float(input('Cuantas horas nocturnas trabajaste? '))
            if night_Hours_Amount > 0:
                break
            print('Favor colocar numeros mayor a 0')
        except ValueError:
            print('Entrada no valida. Escribe un numero mayor a 0.')


regular_amount = round(hourly_Rate * regular_Hours, 2)
extra_amount = round((extra_Hours_Amount * hourly_Rate) * 1.35, 2)
night_amount = round((night_Hours_Amount * hourly_Rate) * 1.15, 2)
total_bruto = round(regular_amount + extra_amount + night_amount, 2)

print(f'''\n\nHola {employee_Name}, tu desglose de nomina es el siguiente:\n
Monto por horas regulares: {regular_amount:.2f}\n
Monto por horas extras: {extra_amount:.2f} (Incluyendo el 35%)\n
Monto por horas nocturnas: {night_amount:.2f} (Incluyendo el 15%)\n
Para un total bruto de: {total_bruto:.2f}''')

total_Horas = round(regular_Hours + extra_Hours_Amount + night_Hours_Amount, 2)
print(f'Horas regulares: {regular_Hours:.2f}')
print(f'Horas extras: {extra_Hours_Amount:.2f}')
print(f'Horas nocturnas: {night_Hours_Amount:.2f}')
print(f'Total de horas: {total_Horas:.2f}')
print(f'Salario por hora: {hourly_Rate:.2f}')

#Trabajar deducciones ISR, AFP, SFS
#Crear Data set que al colocar ID traiga esta info
#Form para agregar y quitar Horas
