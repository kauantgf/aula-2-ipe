print("verificador de idade")
nome = input ("qual seu nome ")
idade = int(input ("qual sua idade "))

if idade > 18:
     print(f"{nome} é maior de idade")
elif idade == 18: # == comparação simples 
      print(f"{nome} você é maior de idade com 18 anos completos")

else:
     print(f"{nome} você é menor de idade")

peso = float(input("Insira seu peso em kg "))
altura = float(input("Insira sua altura em metros"))



try:
      imc = peso / (altura * altura) # imc = float 
      if imc <= 18.5:
            print(f"{nome} seu IMC é de: {imc} portanto, você está abaixo do peso")
      elif imc <= 24.9:
            print(f"{nome} seu IMC é de: {imc} portanto, você está dentro do peso ideal")
      elif imc <= 29.9:
            print(f"{nome} seu IMC é de: {imc} portanto, você está com sobrepeso")
      else:
            print(f"{nome} seu IMC é de: {imc} portanto, você está com obesidade")
except ZeroDivisionError:
            print("O programa não é capaz de dividir por zero!")
except Exception as e:                                             # escolha um dos avisos
      print(f"o programa encontrou problemas, o erro foi: {e}")

