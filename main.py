from perguntas import perguntas, opcoes, respostas, categorias
from jogador import jogador

jogador["nome"] = input("Digite seu nome: ")

print("Escolha uma categoria:")
for categoria in categorias:
    print(categoria)

jogador["categoria"] = input("Digite a categoria: ")

numero= 0
for pergunta in perguntas[jogador["categoria"]]:

    print("\n" + pergunta)

    for opcao in opcoes[jogador["categoria"]][numero]:
        print(opcao)

    resposta = input("Sua resposta: ").upper()

    if resposta == respostas[jogador["categoria"]][numero]:
        print("CORRETO!")
        jogador["pontuacao"] += 1
    else:
        print("INCORRETO!")
        print("A resposta correta era:", respostas[jogador["categoria"]][numero])
 
    numero += 1

print("\n===== RESULTADO =====")
print("Jogador:", jogador["nome"])
print("Pontuação:", jogador["pontuacao"] * 100 / len(perguntas[jogador["categoria"]]), "%")