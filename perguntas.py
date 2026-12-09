#Autor: Iohana Cristina

categorias = (
    "Python",
    "Cultura Pop",
    "História",
    "Literatura",
    "Química Geral"
 ) 

perguntas = {

    "Programação": (
        "Python possui uma estrutura similar a vetores denominada:",
        "O que é um algoritmo?",
        "Qual operador é utilizado para verificar igualdade em Python?",
        "O que é uma variável?",
        "Qual símbolo representa uma soma em Python?",
        "Qual profissional desenvolve programas e sistemas?",
        "Qual comando mostra uma mensagem na tela em Python?",
        "Para que serve um computador?",
        "Qual extensão é utilizada para salvar arquivos Python?",
        "Qual comando é utilizado para receber informações digitadas pelo usuário?"
 ),
    
    "Cultura Pop": (
        "Qual foi o álbum de estreia de Billie Eilish?",
        "Qual cantora lançou o álbum 'Renaissance' em 2022?",
        "Qual música de Miley Cyrus venceu o Grammy de Gravação do Ano em 2024?",
        "Qual cantora interpreta a música 'Happier Than Ever'?",
        "Qual é o nome do álbum de estreia de Olivia Rodrigo?",
        "Qual cantora lançou o álbum 'Lemonade', conhecido por abordar temas de relacionamento e identidade?",
        "Qual artista brasileira lançou o álbum 'Escândalo Íntimo'?",
        "Qual cantora ficou conhecida mundialmente com o álbum 'Born to Die'?",
        "Qual música de Taylor Swift faz parte do álbum 'Midnights' e conta com participação de Lana Del Rey?",
        "Qual cantora lançou o álbum 'The Rise and Fall of a Midwest Princess'?"
    ),
    
    "História": (
        "Em que ano ocorreu a queda do Muro de Berlim?",
        "Quem foi o primeiro presidente do Brasil?",
        "Qual civilização antiga construiu as pirâmides de Gizé?",
        "Qual acontecimento marcou o início da Primeira Guerra Mundial?",
        "Quem assinou a Lei Áurea, que aboliu a escravidão no Brasil?",
        "Em que ano ocorreu a Proclamação da República no Brasil?",
        "Qual era o principal objetivo das Grandes Navegações?",
        "Quem foi o líder da Alemanha durante grande parte da Segunda Guerra Mundial?",
        "Qual povo antigo desenvolveu a democracia em Atenas?",
        "Qual movimento histórico brasileiro teve como objetivo conquistar a independência do país?"
),

    "Literatura": (
        "Quem escreveu 'Dom Casmurro'?",
        "Qual é o gênero literário de 'O Pequeno Príncipe'?",
        "Quem é o autor de 'Cem Anos de Solidão'?",
        "Qual obra é considerada a primeira novela moderna da literatura brasileira?",
        "Quem escreveu 'A Metamorfose'?",
        "Qual é o autor de 'O Senhor dos Anéis'?",
        "Quem escreveu 'Grande Sertão: Veredas'?",
        "Qual é o gênero literário de '1984'?",
        "Quem é o autor de 'O Alquimista'?",
        "Qual obra é considerada um marco do romantismo brasileiro?"
    ),
    
    "Química Geral": (
        "Qual é a unidade básica da matéria?",
        "Qual elemento químico tem o símbolo O?",
        "O que é uma reação química?",
        "Qual é a fórmula química da água?",
        "O que é um ácido segundo a teoria de Arrhenius?",
        "Qual é a unidade de medida da quantidade de substância no Sistema Internacional (SI)?",
        "O que é uma solução saturada?",
        "Qual é a diferença entre uma mistura homogênea e uma heterogênea?",
        "O que significa pH em química?",
        "Qual é a lei que relaciona pressão, volume e temperatura de um gás ideal?"
    )
}

opcoes ={
    "Programação": (
        ("A. Elementos", "B. Matriz", "C. Lista", "D. Índice"),
        ("A. Um conjunto de instruções para resolver um problema","B. Uma peça do computador","C. Um sistema operacional","D. Um programa de edição"),
        ("A. =", "B. ==", "C. !=", "D. +"),
        ("A. Um espaço para armazenar dados","B. Um tipo de teclado","C. Uma página da internet","D. Um programa de desenho"),
        ("A. -", "B. *", "C. +", "D. /"),
        ("A. Professor", "B. Designer", "C. Programador", "D. Fotógrafo"),
        ("A. input()", "B. print()", "C. int()", "D. if"),
        ("A. Criar instruções para o computador", "B. Desenhar no papel", "C. Digitar textos apenas", "D. Navegar na internet"),
        ("A. .html", "B. .py", "C. .css", "D. .txt"),
        ("A. print()", "B. input()", "C. int()", "D. type()")
    ),
    
    "Cultura Pop": (
        ("A. When We All Fall Asleep, Where Do We Go?", "B. Happier Than Ever", "C. Hit Me Hard and Soft", "D. Don't Smile at Me"),
        ("A. Rihanna", "B. Beyoncé", "C. Lady Gaga", "D. Alicia Keys"),
        ("A. Flowers", "B. Wrecking Ball", "C. Used to Be Young", "D. Party in the U.S.A."),
        ("A. Dua Lipa", "B. Billie Eilish", "C. Lorde", "D. Gracie Abrams"),
        ("A. Guts", "B. Sour", "C. Emails I Can't Send", "D. The Secret of Us"),
        ("A. Adele", "B. Beyoncé", "C. Rihanna", "D. Alicia Keys"),
        ("A. Anitta", "B. Ludmilla", "C. Luísa Sonza", "D. IZA"),
        ("A. Lana Del Rey", "B. Florence Welch", "C. Lorde", "D. Marina"),
        ("A. Anti-Hero", "B. Lavender Haze", "C. Snow on the Beach", "D. Bejeweled"),
        ("A. Chappell Roan", "B. Sabrina Carpenter", "C. Tate McRae", "D. Charli XCX")
),
    
    "História": (
        ("A. 1979", "B. 1989", "C. 1991", "D. 2000"),
        ("A. Getúlio Vargas", "B. Dom Pedro II", "C. Deodoro da Fonseca", "D. Juscelino Kubitschek"),
        ("A. Romanos", "B. Gregos", "C. Egípcios", "D. Persas"),
        ("A. Revolução Francesa", "B. Assassinato do arquiduque Francisco Ferdinando", "C. Queda de Roma", "D. Revolução Russa"),
        ("A. Princesa Isabel", "B. Dom Pedro I", "C. Deodoro da Fonseca", "D. Dom João VI"),
        ("A. 1822", "B. 1888", "C. 1889", "D. 1891"),
        ("A. Conquistar territórios na Ásia e buscar novas rotas comerciais", "B. Acabar com as monarquias", "C. Construir ferrovias", "D. Expandir a democracia"),
        ("A. Benito Mussolini", "B. Winston Churchill", "C. Adolf Hitler", "D. Joseph Stalin"),
        ("A. Romanos", "B. Fenícios", "C. Persas", "D. Gregos"),
        ("A. Inconfidência Mineira", "B. Independência do Brasil", "C. Guerra de Canudos", "D. Revolta da Vacina")
),
    
    
  "Literatura": (
        ("A. Machado de Assis", "B. José de Alencar", "C. Jorge Amado", "D. Carlos Drummond de Andrade"),
        ("A. Romance policial", "B. Fábula", "C. Novela filosófica", "D. Conto de terror"),
        ("A. Jorge Luis Borges", "B. Gabriel García Márquez", "C. Pablo Neruda", "D. Mario Vargas Llosa"),
        ("A. Iracema", "B. O Guarani", "C. Memórias Póstumas de Brás Cubas", "D. A Moreninha"),
        ("A. Franz Kafka", "B. George Orwell", "C. Albert Camus", "D. Fiódor Dostoiévski"),
        ("A. C. S. Lewis", "B. J. R. R. Tolkien", "C. George R. R. Martin", "D. Stephen King"),
        ("A. Graciliano Ramos", "B. Guimarães Rosa", "C. Érico Veríssimo", "D. João Cabral de Melo Neto"),
        ("A. Ficção científica distópica", "B. Romance histórico", "C. Comédia romântica", "D. Fantasia medieval"),
        ("A. Paulo Coelho", "B. Clarice Lispector", "C. José Saramago", "D. Rubem Alves"),
        ("A. O Cortiço", "B. Macunaíma", "C. Suspiros Poéticos e Saudades", "D. Vidas Secas")
        ),
        
 "Química Geral": (
        ("A. Molécula", "B. Átomo", "C. Célula", "D. Elétron"),
        ("A. Ouro", "B. Hidrogênio", "C. Oxigênio", "D. Carbono"),
        ("A. Mudança apenas de estado físico", "B. Transformação que forma novas substâncias", "C. Mistura de materiais", "D. Separação de componentes"),
        ("A. CO₂", "B. H₂O", "C. O₂", "D. NaCl"),
        ("A. Substância que libera íons H⁺ em água", "B. Substância que libera íons OH⁻ em água", "C. Substância sem hidrogênio", "D. Qualquer substância sólida"),
        ("A. Grama", "B. Litro", "C. Mol", "D. Newton"),
        ("A. Aquela que ainda dissolve qualquer quantidade de soluto", "B. Aquela que atingiu o limite de soluto dissolvido", "C. Aquela que não possui solvente", "D. Aquela formada por gases"),
        ("A. A homogênea apresenta uma fase e a heterogênea apresenta duas ou mais fases", "B. A homogênea possui apenas sólidos", "C. A heterogênea é sempre líquida", "D. Não existe diferença entre elas"),
        ("A. Potencial de hidrogênio", "B. Pressão de hidrogênio", "C. Peso de hidrogênio", "D. Porcentagem de hidrogênio"),
        ("A. Lei de Newton", "B. Lei de Ohm", "C. Equação dos gases ideais", "D. Lei de Lavoisier")
  )

}

respostas = {
    
    "Programação": (
    "C", "A", "B", "A", "C", "C", "B", "A", "B", "B"
),
    "Cultura Pop": (
        "A", "B", "A", "B", "B", "B", "C", "A", "C", "A"
    ),

    "História": (
        "B", "C", "C", "B", "A", "C", "A", "C", "D", "B"
    ),

    "Literatura": (
        "A", "C", "B", "C", "A", "B", "B", "A", "A", "C"
    ),

    "Química Geral": (
        "B", "C", "B", "B", "A", "C", "B", "A", "A", "C"
    )
}


print("===== PENSA AÍ =====")
print("Escolha uma categoria:")

for categoria in perguntas:
    print(categoria)

categoria_escolhida= input("Digite a categoria desejada: ")
palpites = []
pontuacao = 0
numero_pergunta = 0

for pergunta in perguntas[categoria_escolhida]:
    print("----------------------------")
    print(pergunta)

    for opcao in opcoes[categoria_escolhida][numero_pergunta]:
        print(opcao)

    palpite = input("Digite a sua resposta: ").upper()
    palpites.append(palpite)

    if palpite == respostas[categoria_escolhida][numero_pergunta]:
        pontuacao += 1
        print("CORRETO!")
    else:
        print("INCORRETO!")
        print(f"{respostas[categoria_escolhida][numero_pergunta]} é a resposta correta.")

    numero_pergunta += 1

print("-------------------------------------")
print("           Resultado Final           ")
print("-------------------------------------")

print("Respostas corretas: ", end="")
for resposta in respostas[categoria_escolhida]:
    print(resposta, end=" ")
print()

print("Palpites: ", end="")
for palpite in palpites:
    print(palpite, end=" ")
print()

pontuacao = int(pontuacao / len(perguntas[categoria_escolhida]) * 100)
print(f"Sua pontuação é: {pontuacao}%")
