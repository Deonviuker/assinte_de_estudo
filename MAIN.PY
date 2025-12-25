estudos = []

# 🔹 CARREGAR DADOS DO ARQUIVO
try:
    with open("estudos.txt", "r") as arquivo:
        for linha in arquivo:
            materia, tempo = linha.strip().split(";")
            estudos.append({
                "materia": materia,
                "tempo": tempo
            })
except FileNotFoundError:
    pass  # se o arquivo não existir, começa vazio


while True:
    print("\n📚 Assistente de Estudos")
    print("1 - Registrar estudo")
    print("2 - Ver progresso")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    # 🔹 REGISTRAR ESTUDO
    if opcao == "1":
        materia = input("Qual matéria você estudou? ")
        tempo = input("Quanto tempo estudou (em minutos)? ")

        estudos.append({
            "materia": materia,
            "tempo": tempo
        })

        # 🔹 SALVAR NO ARQUIVO
        with open("estudos.txt", "a") as arquivo:
            arquivo.write(f"{materia};{tempo}\n")

        print("✅ Estudo registrado com sucesso!")

    # 🔹 VER PROGRESSO
    elif opcao == "2":
        if len(estudos) == 0:
            print("📭 Nenhum estudo registrado ainda.")
        else:
            print("\n📊 Progresso de Estudos:")
            total_tempo = 0

            for estudo in estudos:
                print(f"- {estudo['materia']} : {estudo['tempo']} minutos")
                total_tempo += int(estudo["tempo"])

            print(f"\n⏱️ Tempo total estudado: {total_tempo} minutos")

    # 🔹 SAIR
    elif opcao == "3":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida. Tente novamente.")
