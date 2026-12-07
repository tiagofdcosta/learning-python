                # EXERCICIO: 
    # Temos uma lista de arquivos. Necessitamos saber os nomes dos ficheiros com extensao .txt

import re

files = "file1.txt file2.txt tiago.webp screen.txt"
pattern = r"\b\S+\.txt\b"

"""
\b: limite entre uma palavra e o que não é palavra.
\S+: um ou mais caracteres que não sejam espaços.
\.: um ponto literal (. sozinho tem outro significado em regex).
txt: o texto literal txt.
\b: limite depois de txt.
"""

txt_files = re.findall(pattern, files)
print(f"Os ficheiros sao: {txt_files}")




                # EXERCICIO: 
    # validar se um email termina em: @gmail.com
text = "t.costa@gmail.com"
pattern = r"@gmail.com$"

valid = re.search(pattern, text)
if valid: print("\nEmail Valido")
else: print("Email nao valido ")
