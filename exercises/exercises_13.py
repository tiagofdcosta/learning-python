                    # EXERCICIOS
    # Encontra as palavras de 4 a 6 letras no seguinte texto

import re

words = "ola amanha casa mar vinho arvore paralelo"
pattern = r"\b\w{4,6}\b"
matches = re.findall(pattern, words)
print(f"Palavras de 4 a 6 letras: {matches}")



                    # EXERCICIO
# Encontra uma palavra com mais de 6 letras
words = "ola amanha casa mar vinho arvore p34343aralelo"
pattern = r"\b\w{6,}\b"
matches = re.findall(pattern, words)
print(f"Palavras com mais de 6 letras: {matches}")
