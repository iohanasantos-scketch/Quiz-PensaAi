import csv
from jogador import jogador


ARQUIVO_RANKING = "ranking.csv"
def salvar_pontuacao(nome, pontos):
    with open(ARQUIVO_RANKING, "a", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([nome, pontos])

def mostrar_ranking():
    jogador = []

    with open(ARQUIVO_RANKING, "r", newline="") as arquivo:
        leitor = csv.reader(arquivo)

        for linha in leitor:
            jogador.append(linha)
            
    jogador.sort(key=lambda jogador: int(jogador[1]), reverse=True)

    print("\n=== RANKING ===")

    for posicao, jogador in enumerate(jogador, start=1):
        print(f"{posicao}º - {jogador[0]}: {jogador[1]} pontos")