import time

def tela_inicial():
    print("=" * 50)
    print("🎮 JOGO DE PERGUNTAS - DESENVOLVIMENTO DE SISTEMAS")
    print("=" * 50)
    print("Regras:")
    print("- Cada fase tem 10 perguntas")
    print("- Começa com 3 estrelas ⭐⭐⭐")
    print("- Acertou: +1 estrela ⭐")
    print("- Errou: -1 estrela ⭐")
    print("- 5 erros = REPROVADO ❌")
    print("=" * 50)
    input("Pressione ENTER para começar...")
    print("\n")


def fazer_fase(fase, perguntas):
    estrelas = 3
    erros = 0

    print(f"\n🌟 FASE {fase} 🌟")
    time.sleep(1)

    for i, pergunta in enumerate(perguntas, 1):
        print(f"\nPergunta {i}: {pergunta['pergunta']}")
        for opcao in pergunta['opcoes']:
            print(opcao)

        # validação da resposta
        while True:
            resposta = input("Digite a letra da resposta: ").strip().upper()
            if resposta in ("A", "B", "C", "D"):
                break
            print("Entrada inválida. Digite A, B, C ou D.")

        if resposta == pergunta['resposta']:
            estrelas += 1
            print("✅ Resposta correta!")
        else:
            estrelas -= 1
            erros += 1
            print("❌ Resposta errada!")

        print(f"⭐ Estrelas: {estrelas} | ❌ Erros: {erros}")

        if erros == 5:
            print("\n🚫 Você errou 5 perguntas. REPROVADO!")
            return False

    print("\n🎉 Fase concluída!")
    return True


def trava_lingua(texto):
    print("\n😵‍💫 TRAVA-LÍNGUA 😵‍💫")
    print(texto)
    input("\nPressione ENTER para continuar...")


fase1 = [
    {"pergunta": "O que é um algoritmo?",
     "opcoes": ["A) Um programa pronto", "B) Uma sequência de passos", "C) Um hardware", "D) Um erro"],
     "resposta": "B"},

    {"pergunta": "Qual comando imprime algo na tela em Python?",
     "opcoes": ["A) echo()", "B) show()", "C) print()", "D) write()"],
     "resposta": "C"},

    {"pergunta": "Qual tipo de dado guarda números inteiros?",
     "opcoes": ["A) float", "B) string", "C) int", "D) bool"],
     "resposta": "C"},

    {"pergunta": "Qual símbolo é usado para comentários em Python?",
     "opcoes": ["A) //", "B) #", "C) /* */", "D) --"],
     "resposta": "B"},

    {"pergunta": "Qual estrutura repete código?",
     "opcoes": ["A) if", "B) else", "C) for", "D) print"],
     "resposta": "C"},

    {"pergunta": "True e False são do tipo:",
     "opcoes": ["A) int", "B) float", "C) bool", "D) string"],
     "resposta": "C"},

    {"pergunta": "Qual operador significa 'igual'?",
     "opcoes": ["A) =", "B) ==", "C) !=", "D) <"],
     "resposta": "B"},

    {"pergunta": "O que é uma variável?",
     "opcoes": ["A) Um valor fixo", "B) Um erro", "C) Um espaço para guardar dados", "D) Um comando"],
     "resposta": "C"},

    {"pergunta": "Qual desses é um banco de dados?",
     "opcoes": ["A) Python", "B) MySQL", "C) HTML", "D) CSS"],
     "resposta": "B"},

    {"pergunta": "Qual função lê dados do usuário?",
     "opcoes": ["A) print()", "B) input()", "C) read()", "D) scan()"],
     "resposta": "B"}
]

fase2 = [
    {"pergunta": "Qual é a principal função de um algoritmo?",
     "opcoes": [
         "A) Armazenar dados em banco de dados",
         "B) Definir uma sequência lógica de passos para resolver um problema",
         "C) Criar interfaces gráficas automaticamente",
         "D) Compilar códigos em linguagem de máquina"
     ],
     "resposta": "B"},

    {"pergunta": "No git, qual comando envia alterações para o repositório remoto?",
     "opcoes": [
         "A) git pull",
         "B) git commit",
         "C) git push",
         "D) git merge"
     ],
     "resposta": "C"},

    {"pergunta": "O que significa HTML?",
     "opcoes": [
         "A) Hyper Trainer Marking Language",
         "B) Hyper Text Markup Language",
         "C) High Text",
         "D) Hyperlink and Text Markup Language"
     ],
     "resposta": "B"}
]

fase3 = fase1


tela_inicial()

if fazer_fase(1, fase1):
    trava_lingua("O rato roeu a roupa do rei de Roma.")
else:
    exit()

if fazer_fase(2, fase2):
    trava_lingua("Três pratos de trigo para três tigres tristes.")
else:
    exit()

if fazer_fase(3, fase3):
    trava_lingua("Num ninho de mafagafos há cinco mafagafinhos.")
else:
    exit()

print("\n🏆 PARABÉNS! VOCÊ PASSOU TODAS AS FASES! 🏆")