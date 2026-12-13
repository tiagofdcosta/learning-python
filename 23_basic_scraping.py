                    # SCRAPING
    # Extrair dados de uma pagina Web

        # Com Requests
            # VANTAGENS: Rapido, Facil de implementar
            # DESVANTAGENS: Nao se pode saltar Playwall nem Cpachas, Muito Manualpara encontrar o que interessa, Nao se pode navegar.


import requests
import re

url = "https://www.apple.com/pt/macbook-air/"

response = requests.get(url)

if response.status_code == 200:
  print('Petiçao com Exito')

  html = response.text
  # print(html)

        # Expressao regular RegEX para encontrar o preço
  price_pattern = r'<span class="rc-prices-fullprice">(.*?)</span>'
  match = re.search(price_pattern, html)

  if match:
    print(f"O preço do Produto é: {match.group(1)}")

        # get the title if the patter is found
  title_pattern = r'<title>(.*?)</title>'
  match = re.search(title_pattern, html)

  if match:
    print(f"O Titulo da WEB é: {match.group(1)}")
