import random

# Palavras divididas por dificuldade (10 de cada)
palavras = {
    "facil": {
        "sol": "Estrela que ilumina a Terra",
        "gato": "Animal doméstico que mia",
        "casa": "Lugar onde se mora",
        "uva": "Fruta roxa ou verde usada para fazer vinho",
        "bola": "Objeto usado para jogar futebol",
        "carro": "Veículo com rodas e motor",
        "livro": "Objeto que contém páginas e histórias",
        "peixe": "Animal que vive na água",
        "flor": "Parte colorida de uma planta",
        "mesa": "Móvel com tampo usado para refeições"
    },
    "medio": {
        "escola": "Lugar onde se estuda",
        "violao": "Instrumento musical de cordas",
        "planeta": "Corpo celeste que orbita uma estrela",
        "cachorro": "Animal considerado o melhor amigo do homem",
        "bicicleta": "Veículo de duas rodas movido a pedal",
        "computador": "Máquina usada para processar informações",
        "telefone": "Dispositivo usado para se comunicar à distância",
        "janela": "Abertura em uma parede que deixa entrar luz",
        "montanha": "Elevação natural de terreno",
        "rio": "Curso de água que corre para o mar"
    },
    "dificil": {
        "astronauta": "Profissão relacionada ao espaço",
        "microscopio": "Instrumento usado para ver coisas pequenas",
        "helicoptero": "Meio de transporte aéreo com hélices",
        "hipopotamo": "Animal grande que vive em rios",
        "circuito": "Conjunto de componentes elétricos conectados",
        "oxigenio": "Elemento químico essencial para a respiração",
        "arquitetura": "Arte e técnica de projetar edifícios",
        "paralelepipedo": "Sólido geométrico com seis faces retangulares",
        "ecosistema": "Conjunto de seres vivos e ambiente em interação",
        "fotossintese": "Processo das plantas para produzir alimento"
    }
}

# Sorteia uma dificuldade (sem o jogador saber)
dificuldade = random.choice(list(palavras.keys()))
palavra, dica = random.choice(list(palavras[dificuldade].items()))
palavra_oculta = ["_"] * len(palavra)

tentativas = 6
letras_erradas = []

print("=== JOGO DA FORCA ===")
print(f"Dica: {dica}")

# Loop principal
while tentativas > 0 and "_" in palavra_oculta:
    print("\nPalavra:", " ".join(palavra_oculta))
    print(f"Tentativas restantes: {tentativas}")
    print("Letras erradas:", " ".join(letras_erradas))

    tentativa = input("Digite uma letra ou arrisque a palavra: ").lower()

    # Se o jogador tentar chutar a palavra inteira
    if len(tentativa) > 1:
        if tentativa == palavra:
            print(f"\n🎉 Parabéns! Você acertou! A palavra era: {palavra}")
            break
        else:
            print(f"\n❌ Você errou o chute! A palavra era: {palavra}")
            break

    # Jogada com apenas uma letra
    if tentativa in palavra:
        for i, l in enumerate(palavra):
            if l == tentativa:
                palavra_oculta[i] = tentativa
        print("✅ Boa! A letra está na palavra.")
    else:
        if tentativa not in letras_erradas:
            letras_erradas.append(tentativa)
            tentativas -= 1
            print("❌ Essa letra não existe na palavra.")
        else:
            print("⚠️ Você já tentou essa letra.")

# Resultado final (caso o loop termine por tentativas ou vitória por letras)
if "_" not in palavra_oculta:
    print(f"\n🎉 Parabéns! Você venceu! A palavra era: {palavra}")
elif tentativas == 0:
    print(f"\n😢 Você perdeu! A palavra era: {palavra}")
