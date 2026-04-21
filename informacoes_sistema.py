import platform

print("==========SySpecs==========")

while True:
  print("\nMenu")
  print("1. informações básicas")
  print("2. Informações do sistema operacional")
  print("3. Sair")

  opcao = int(input("Opção: "))

  if opcao == 1:
    sistema = platform.system()
    nome = platform.node()
    print(f"O nome do seu computador é {nome}")
    print(f"O seu sistema é {sistema}")

  elif opcao == 2:
    plataforma = platform.system()
    versao = platform.release()
    print(f"O seu sistema é {plataforma}")
    print(f"Na versão: {versao}")

  elif opcao == 3:
    print("Até logo!")
    break

  else:
    print("Opção inválida!")