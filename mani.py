print("Olá! Bem-vindo ao Dicionário de Gírias!")
print("Digite uma palavra em LETRAS MAIÚSCULAS para descobrir seu significado.")
print("Você pode consultar 5 palavras.")

meme_dict = {
    "STALKEAR": "Investigar a vida de alguém online",
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "VDD": "Abreviação da palavra 'verdade'",
    "BISCOITAR": "Postar algo apenas para chamar a atenção",
    "HATER": "Pessoa que está constantemente criticando os outros",
    "VLW": "Abreviação da palavra 'valeu'"
}

for i in range(5):
    word = input("Digite uma palavra: ")

    if word in meme_dict.keys():
        print("Significado:", meme_dict[word])
    else:
        print("Essa palavra não está no dicionário.")
