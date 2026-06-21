# ❌ Jogo da Velha em Python ⭕

Um jogo da velha clássico desenvolvido em Python para rodar diretamente no terminal. O projeto foi construído focando na lógica de matrizes, tratamento de erros e validação de jogadas.

## 🚀 Funcionalidades

- **Escolha de Símbolos:** O Jogador 1 pode escolher entre "X" ou "O" no início da partida.
- **Alternância Automática:** O sistema gerencia as rodadas trocando o turno entre os jogadores.
- **Validação de Posições:** Impede que o usuário selecione coordenadas fora do tabuleiro (0 a 2) ou jogue em uma casa já ocupada.
- **Verificação de Vitória:** Checa automaticamente linhas, colunas e diagonais.
- **Detecção de Velha (Empate):** Identifica quando o tabuleiro está cheio e encerra o jogo caso não haja vencedores.
- **Interface Limpa:** Uso de saltos de linha para manter o terminal atualizado e sem poluição visual.

## 🛠️ Tecnologias Utilizadas

- **Python 3** (Sem bibliotecas externas).

## 🎲 Como Jogar

### Pré-requisitos
Você precisa ter o Python instalado na sua máquina.

### Execução
1. Baixe o arquivo `jogo_da_velha.py` (ou o nome que você deu ao seu arquivo).
2. Abra o terminal na pasta onde o arquivo foi salvo.
3. Execute o comando:
```bash
python jogo_da_velha.py
``` 


## 🧠 Funcionamento do Código

Abaixo está a explicação detalhada de como cada bloco do programa foi estruturado para controlar a lógica do jogo:

### 1. Estrutura do Tabuleiro
O tabuleiro é inicializado como uma **matriz 3x3** (uma lista contendo três listas). A função `desenharTabuleiro` percorre essa matriz e utiliza o método `.join()` para inserir barras verticais (`|`) entre os espaços, gerando o visual clássico no terminal.
> **Detalhe:** O uso do `enumerate()` na função de desenho permite verificar o índice da linha atual, garantindo que as linhas tracejadas (`---------`) só sejam desenhadas *entre* as jogadas, sem sobrar nenhuma barra que não faz sentido existir no fundo do tabuleiro.

### 2. Definição de Símbolos
O programa recebe a escolha do Jogador 1 e trata o texto imediatamente. A partir disso, estruturas condicionais determinam os símbolos de ambos os jogadores e definem quem inicia a partida.
* **`.upper()` e `.strip()`:** Evitam bugs caso o usuário digite a letra minúscula (ex: "x") ou insira espaços em branco sem querer (ex: "X ").
* **`jogadorAtual`:** Começa guardando o símbolo do Jogador 1 para ditar o início da rodada.

### 3. Controle de Turnos e Loops
Todo o jogo roda dentro de um loop principal `while True`. A cada rodada, a tela do terminal é "limpa" visualmente antes de redesenhar o tabuleiro atualizado.
* **`print("\n" * 30)`:** Uma solução que utilizamos para simular a limpeza da tela sem precisar importar bibliotecas externas (como a `os`).
* **Loops de Validação:** Existem dois loops `while` independentes que forçam o usuário a digitar apenas coordenadas válidas (entre `0` e `2`) para a linha e a coluna, impedindo que o programa quebre por índices inexistentes.

### 4. Validação de Ocupação
Antes de registrar a jogada, o sistema faz uma verificação de segurança na matriz:
* **Se a coordenada estiver vazia (`" "`):** O símbolo do `jogadorAtual` é inserido com sucesso.
* **Bloco `else` (Casa Ocupada):** Impede que um jogador sobreponha a jogada do outro. O comando `continue` é acionado para reiniciar o loop principal imediatamente para o **mesmo jogador**, sem alternar o turno injustamente.

### 5. Verificação de Vitória
O algoritmo realiza varreduras lógicas na matriz logo após cada jogada válida, checando as três formas possíveis de ganhar:
1. **Linhas:** Olhando diretamente cada lista interna da matriz.
2. **Colunas:** Fixando um índice de `0` a `2` e varrendo verticalmente.
3. **Diagonais:** Checando manualmente as coordenadas cruzadas (`[0][0], [1][1], [2][2]` e `[0][2], [1][1], [2][0]`).
> **Detalhe:** A verificação utiliza a comparação encadeada do Python (ex: `l[0] == l[1] == l[2] != " "`). O teste final `!= " "` é crucial, pois impede que o jogo termine e dê vitória para três espaços vazios alinhados no início do jogo.

### 6. Detecção de Velha e Alternância
Caso nenhuma condição de vitória seja atingida, o jogo precisa decidir o próximo passo:
* **Varredura de Empate:** O código assume que deu "Velha" (`velha = True`) e procura pelo caractere de espaço vazio (`" "`) no tabuleiro. Se encontrar algum, a variável muda para `False` e o jogo continua.
* **Troca de Turno:** Se ainda houver espaço, uma condicional inverte o `jogadorAtual` (se era X, vira O; se era O, vira X), passando a vez de forma automatizada para o próximo jogador.

