#Autor: Iohana Cristina

from perguntas import perguntas, opcoes, respostas, categorias
from jogador import jogador

def pedir_nome():
    jogador["nome"] = input("Digite seu nome: ")
    
def escolher_categoria():
    print("Escolha uma categoria:")
    for categoria in categorias:
        print(categoria)
        
    jogador["categoria"] = input("Digite a categoria: ")
    
def fazer_perguntas():
    numero = 0
    
    for pergunta in perguntas[jogador["categoria"]]:
        print("\n" + pergunta)
        
        for opcao in opcoes[jogador["categoria"]][numero]:
            print(opcao)
            
    resposta = input("Digite a sua resposta: ").upper()
    
    if resposta == respostas[jogador["categoria"]][numero]:
        print("Resposta correta!")
        jogador["pontuacao"] += 1
    else:
        print("Resposta incorreta!")
        print("A resposta correta é:", respostas[jogador["categoria"]][numero])
    numero += 1
    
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
        