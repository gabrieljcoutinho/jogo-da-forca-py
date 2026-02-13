# Jogo da Forca em Python

Um jogo clássico da forca desenvolvido em Python, que utiliza lógica de dicionários e manipulação de listas para criar uma experiência interativa via terminal. O jogo conta com um sistema inteligente de níveis de dificuldade e dicas personalizadas.

## Funcionalidades Principais

* **Dificuldade Dinâmica:** O jogo seleciona automaticamente entre os níveis *Fácil*, *Médio* e *Difícil*, sem revelar ao jogador qual foi escolhido.
* **Banco de Palavras Temático:** Contém 30 palavras cadastradas, cada uma com uma dica específica para auxiliar o jogador.
* **Mecânica de Chute Dupla:** Permite que o jogador tente adivinhar letra por letra ou arrisque a palavra completa de uma vez.
* **Gestão de Estado:** O sistema controla o número de tentativas restantes e armazena as letras erradas para evitar repetições.
* **Feedback em Tempo Real:** Interface limpa no console que mostra o progresso da palavra oculta e o status das tentativas.

## Tecnologias Utilizadas

* **Python 3.x:** Linguagem base do projeto.
* **Biblioteca `random`:** Utilizada para garantir que cada partida seja única através do sorteio aleatório de palavras e categorias.

## Como Jogar

1.  Certifique-se de ter o Python instalado em sua máquina.
2.  Baixe o arquivo do código (ex: `forca.py`).
3.  Execute o script através do terminal:
    ```bash
    python forca.py
    ```
4.  Leia a dica exibida e comece a digitar as letras. Você tem **6 tentativas** antes do "enforcamento".

## Estrutura do Código

* **Dicionário de Palavras:** Organizado por chaves de dificuldade, facilitando a expansão futura para novos níveis.
* **Loop de Jogo (`while`):** Gerencia o fluxo da partida enquanto o jogador ainda possui tentativas e não descobriu a palavra.
* **Validações:** O código verifica se a letra já foi tentada e se o palpite da palavra inteira está correto ou incorreto.

---

## Exemplo de Execução

```text
=== JOGO DA FORCA ===
Dica: Animal considerado o melhor amigo do homem

Palavra: _ _ _ _ _ _ _ _
Tentativas restantes: 6
Letras erradas: 
Digite uma letra ou arrisque a palavra:
