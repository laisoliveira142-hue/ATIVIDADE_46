# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.
quantidade = 0 
soma = 0
while True:
    nota= float(input("Insira sua nota: "))
    soma+= nota
    quantidade += 1
    continuar = input("Deseja continuar? (s/n): ").strip().lower()
    if continuar!= 's':
        break
if quantidade > 0:
    media = soma / quantidade
    print(f"\nQuantidade de notas: {quantidade}")
    print(f"Média geral: {media:.2f}")
else:
    print("Nenhuma nota foi informada.")