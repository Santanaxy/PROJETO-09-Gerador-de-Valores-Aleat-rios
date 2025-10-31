# Projeto 09 — Gerador de Valores Aleatórios

import random  # Importa o módulo para gerar números aleatórios

print("===== GERADOR DE VALORES ALEATÓRIOS =====")

while True:
    try:
        quantidade = int(input("Quantos números aleatórios deseja gerar? "))
        inicio = int(input("Digite o valor inicial do intervalo: "))
        fim = int(input("Digite o valor final do intervalo: "))

        if inicio > fim:
            print("⚠️ O valor inicial deve ser menor que o final.")
            continue

        print("\n🔢 Números gerados:")
        for i in range(quantidade):
            numero = random.randint(inicio, fim)
            print(f"{i + 1}: {numero}")

        repetir = input("\nDeseja gerar novamente? (s/n): ").lower()
        if repetir != "s":
            print("👋 Encerrando o gerador. Até logo!")
            break

    except ValueError:
        print("⚠️ Por favor, digite apenas números inteiros válidos.")