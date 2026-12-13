# Permite enviar pedidos HTTP para obter o conteúdo de uma página.
import requests
# Converte o HTML recebido numa estrutura que podemos pesquisar.
from bs4 import BeautifulSoup
# Constrói endereços absolutos a partir de links relativos.
from urllib.parse import urljoin

# Obtém e extrai informações da página indicada.
def scrape_url(url: str):
  # Faz um pedido GET e define um limite de 30 segundos para a resposta.
  response = requests.get(url, timeout=30)
  # Interrompe o programa se o servidor devolver um erro HTTP.
  response.raise_for_status()

  # Analisa o HTML da página.
  soup = BeautifulSoup(response.text, 'html.parser')

  # Encontra os títulos principais (elementos <h1>) e apresenta-os.
  titles = [heading.get_text(strip=True) for heading in soup.find_all('h1')]
  print('Títulos:')
  print(titles)

  # Recolhe os links da página e converte os endereços relativos em absolutos.
  links = [
    urljoin(url, anchor['href'])
    for anchor in soup.find_all('a', href=True)
  ]
  print('\nLinks:')
  # Apresenta cada link numa linha.
  for link in links:
    print(link)

  # Extrai e apresenta todo o texto visível da página.
  all_text = soup.get_text(separator=' ', strip=True)
  print('\nTexto da página:')
  print(all_text)

  # Procura a área principal do conteúdo.
  main = soup.find('main')
  if main is None:
    # Informa claramente se a página não tiver um elemento <main>.
    raise ValueError('O elemento <main> não foi encontrado na página.')

  # Apresenta apenas o texto que está dentro do elemento <main>.
  print('\nTexto do elemento <main>:')
  print(main.get_text(separator=' ', strip=True))

  # Procura a imagem definida nos metadados Open Graph da página.
  og_image = soup.find('meta', property='og:image')
  if og_image and og_image.get('content'):
    print('\nImagem Open Graph:')
    # Converte o endereço da imagem num URL absoluto antes de o apresentar.
    print(urljoin(url, og_image['content']))
  else:
    # A página pode não definir uma imagem Open Graph.
    print('\nImagem Open Graph não encontrada.')

# Executa a extração no endereço do portfolio.
scrape_url('https://tiagofdcosta.github.io')
