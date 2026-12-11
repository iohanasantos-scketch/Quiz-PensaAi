#Autor: Iohana Cristina

from perguntas import perguntas, opcoes, respostas, categorias
from jogador import jogador
from ranking import salvar_pontuacao

def pedir_nome():
    jogador["nome"] = input("Digite seu nome: ")
    
def escolher_categoria():
    print("Escolha uma categoria:")
    for categoria in categorias:
        print(categoria)
        
    jogador["categoria"] = input("Digite a categoria: ")

def fazer_perguntas():
    numero_pergunta = 0

    for pergunta in perguntas[jogador["categoria"]]:
        print("\n" + pergunta)

        for opcao in opcoes[jogador["categoria"]][numero_pergunta]:
            print(opcao)

        palpite = input("Digite sua resposta: ").upper().strip()

        if palpite == respostas[jogador["categoria"]][numero_pergunta]:
            jogador["pontuacao"] += 1
            print("CORRETO!")
        else:
            print("INCORRETO!")
            print(f"{respostas[jogador['categoria']][numero_pergunta]} é a resposta correta.")

        numero_pergunta += 1

        
    
def mostrar_resultado():
        print("\n ======RESULTADO======")
        print("Jogador:", jogador["nome"])
        
        porcentagem = jogador["pontuacao"] / len(perguntas[jogador["categoria"]]) * 100
        
        print("Pontuação:", porcentagem, "%")
        

def iniciar_quiz():
        pedir_nome()
        escolher_categoria()
        fazer_perguntas()
        mostrar_resultado()
        
        salvar_pontuacao(jogador["nome"], jogador["pontuacao"])