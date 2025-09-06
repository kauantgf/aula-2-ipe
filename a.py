print ("verificador de consumo")
marca = input ("insira a marca do seu veiculo? ")
modelo = input("insira o modelo do seu veiculo? ")
kmlitro = int (input("insira o km q seu carro faz por litro?" ))

try:
    imc = kmlitro # imc(e se)
    if imc <=6:
        print (f"seu {marca} {modelo} tem um consumo de {kmlitro}km/litros e isso é considerado um consumo altisimo")
    elif imc <=9:
        print (f" seu {marca} {modelo} tem um consumo de {kmlitro}km/litros e isso é considerado um consumo alto")
    elif imc <=12:
        print(f"seu {marca} {modelo} tem um consumo de {kmlitro}km/litro e isso é considerado um consumo médio ") 
    elif imc <=15:
        print(f"seu {marca} {modelo} tem um consumo {kmlitro}km/litros e isso é considerado um consumo bom")
    elif imc <15:
        print(f"seu {marca} {modelo} tem um consumo de {kmlitro}km/litro e isso é considerado um consumo ótimo")
except ZeroDivisionError:
    print("O programa não é capaz de dividir por zero!")



