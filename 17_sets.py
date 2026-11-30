                    # SETS
        # Classe de caracteres escritoentre [] e casa um unico caracter dentro da lista

import re

# [: Coincide com qualquer caracter dentro dos []
username = "tiago_costa88"
pattern = r"^[\w._%+-]+$"

match = re.search(pattern, username)
if match:
    print("Usuario Correcto", match.group())
else:
    print("Usuario Invalido")                       # Invaldo se o user tiver por exemplo: $



    # [^] : Coincide com qualquer caracter que nao esta dentro de []
text = "Ola mundo"
pattern = r"[^aeiou]"                   # ^ funciona como uma negaçao. todos que nao seja aeiou
matches = re.findall(pattern, text)
print(matches)



    # Encontrar as vogais de uma palavra
text = "Ola mundo"
pattern = r"[aeiou]"
matches = re.findall(pattern, text)
print(matches)



    # Uma Regex para encontrar as palavras: man, fan, van, mas ignora o resto
text = "man ran fan nan ban"
pattern = r"[mfb]an"            # que comecem por "mfb" e acabem em "an"



    # Encontrar um rango de numeros
text = "129834"
pattern = r"[2-4]"

match = re.findall(pattern, text)
print(match)


    # Encontrar letras de a-z
pattern = r"[a-z]"                  # so encontr maiusculas


    # Encontrar todas as letras e numeros (maiusculas, minusculas, com e sem acento e numeros)
pattern = r"[A-Za-z0-9áéíóúàèìòù]"                  # sem +: encontra "Ola Mundo"
pattern = r"[A-Za-z0-9áéíóúàèìòù]+"                 # com +: encontra as letras separadas: o, l, a, m, u, n, d, o


