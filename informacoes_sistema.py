import platform
import getpass
from time import strftime

print("==========SySpecs==========")

while True:
  print("\nMenu")
  print("1. informações básicas")
  print("2. Informações do sistema operacional")
  print("3. Informações do Python")
  print("4. Arquitetura")
  print("5. Processador")
  print("6. Usuário")
  print("7. Data e hora")
  print("8. Resumo completo")
  print("9. Sair")

  opcao = int(input("Opção: "))

  sistema = platform.system()
  processador = platform.processor()
  arquitetura = platform.architecture()[0]
  nome = platform.node()
  usuario = getpass.getuser()
  versao = platform.release()
  python = platform.python_version()
  data = strftime("%d/%m/%y")
  hora = strftime("%H:%M")

  if opcao == 1:
    print(f"O nome do seu computador é {nome}")
    print(f"O seu sistema é {sistema}")

  elif opcao == 2:
    print(f"O seu sistema é {sistema}")
    print(f"Na versão: {versao}")

  elif opcao == 3:
    print(f"Versão do Python: {python}")
  
  elif opcao == 4:
    print(f"Arquitetura: {arquitetura}")

  elif opcao == 5:
    print(f"Processador: {processador}")

  elif opcao == 6:
    print(f"Usuário: {usuario}")

  elif opcao == 7:
    print(f"Data: {data}")
    print(f"Hora: {hora}")
  
  elif opcao == 8:
    print("===== RESUMO DO SISTEMA =====")
    print(f"Nome: {nome}")
    print(f"Sistema: {sistema}")
    print(f"Versão: {versao}")
    print(f"Arquitetura: {arquitetura}")
    print(f"Python: {python}")

  elif opcao == 9:
    print("Até logo!")
    break

  else:
    print("Opção inválida!")