                    # EXERCICIO
    # Verificador de emails

import re

email = input("Inserir email:")
# email = "o.que+seja@shopping.online"
# email = "tiago@gov.co.uk"

#pattern = r"/[\w._%+-]+@[\w.-]+\.[a-zA-A-Z]{2,4}/"
pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+"

"""
1. [A-Za-z0-9._%+-]+`   — o nome antes do @. Aceita letras sem acentos, números e os símbolos . _ % + -. O + significa “um ou mais”.
2. @    — exige o símbolo.
3. [A-Za-z0-9-]+   — aceita uma parte do domínio com minusculas, maiusculas, numeros de 0-9 e o - (ex: co-uk).
4. ?:\.[A-Za-z0-9-]+)+   — exige pelo menos mais uma parte do domínio, começada por um ponto. \. significa um ponto literal; os parênteses juntam as peças, e o + faz essa sequência aparecer uma ou mais vezes.
"""

matches = re.fullmatch(pattern, email)
print(matches)

if matches:
    print("Email Valido")
else:
    print("Email Invalido")
