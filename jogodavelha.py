tabuleiro = [
    [" ", " ", " "], # Linha 0
    [" ", " ", " "], # Linha 1
    [" ", " ", " "]  # Linha 2 
]

def desenharTabuleiro(tabuleiro):
    for i, linha in enumerate(tabuleiro):
        print(" | ".join(linha))
        if i < 2:
            print("---------")

escolha = input("Jogador 1, você deseja ser o X ou a O: ").upper().strip()
if escolha == "X":
    jogadorUm = "X"
    jogadorDois = "O"
else:
    jogadorUm = "O"
    jogadorDois = "X"

jogadorAtual = jogadorUm

print("\nAgora que o primeiro jogador definiu qual símbolo utilizar, vamos começar a rodada!")
print(f"Jogador 1 é {jogadorUm} e Jogador 2 é {jogadorDois}\n")

while True:
    print("\n" * 30)
    desenharTabuleiro(tabuleiro)

    print(f"\nTurno do Jogador: {jogadorAtual}")

    while True:
        linha = int(input("Digite a linha (0, 1 ou 2): "))
        if 0 <= linha <= 2:
            break  
        print("Linha inválida! Digite um valor entre 0 a 2!")

    while True:
        coluna = int(input("Digite a coluna (0, 1 ou 2): "))
        if 0 <= coluna <= 2:  
            break  
        print("Coluna inválida! Digite um valor entre 0 a 2!")

    if tabuleiro[linha][coluna] == " ":
        tabuleiro[linha][coluna] = jogadorAtual
        print("Sua jogada foi registrada com sucesso!")

        venceu = False

        # Verificação de Linhas
        for l in tabuleiro:
            if l[0] == l[1] == l[2] != " ":
                venceu = True

        # Verificação de Colunas
        for c in range(3):
            if tabuleiro[0][c] == tabuleiro[1][c] == tabuleiro[2][c] != " ":
                venceu = True

        # Verificação de Diagonais
        if tabuleiro[0][0] == tabuleiro[1][1] == tabuleiro[2][2] != " ":
            venceu = True
        elif tabuleiro[0][2] == tabuleiro[1][1] == tabuleiro[2][0] != " ":
            venceu = True

        if venceu:
            print("\n" * 30)
            desenharTabuleiro(tabuleiro)

            if jogadorAtual == jogadorUm:
                 vencedor_nome = 1
            else:
                 vencedor_nome = 2
                 
            print(f"Meus parabéns, o jogador {vencedor_nome} venceu esta partida!")
            break

        # Verificação de Velha
        velha = True
        for l_tabuleiro in tabuleiro:
             if " " in l_tabuleiro:
                velha = False

        if velha:
            print("\n" * 30)
            desenharTabuleiro(tabuleiro)
            print("A rodada deu VELHA. Portanto ninguém venceu!")
            break

        # Alternância de Turnos
        if jogadorAtual == jogadorUm:
            jogadorAtual = jogadorDois
        else:
            jogadorAtual = jogadorUm
            
    else:
        # Se a posição estiver ocupada, avisa e reinicia o loop principal para pedir novos inputs
        input("A posição que você escolheu está ocupada! Pressione Enter para tentar novamente...")
        continue