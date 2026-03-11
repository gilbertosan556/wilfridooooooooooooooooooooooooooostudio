while True:
    try:
        num = int(input("Dame un numero: "))
        inverso = 1 / num
        break
    except ValueError:
        prin(" poravor introduce un numero entero")
    except :      
      print(f"El inverso de {num} es {inverso}")
    print(" poravor introduce un numero entero")
# while True:
#     try:
#         num = int (input("DE QUE NUMERO SERA LA TABLA DE MULTIPLICAR: "))
#         break
#     except ValueError:
#         prin(" poravor introduce un numero entero")
# iter = 0 
# while iter < 11: 
#     print(f"{num} * {iter} = {num*iter}")
#     iter = iter + 1