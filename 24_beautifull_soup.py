                    # SCRAPING

        # pip3 install bs4 --break-system-packages
        # https://www.crummy.com/software/BeautifulSoup/

                 # Com Beautifull Soup
                    # VANTAGENS: Rapido, Facil de implementar, Facil de encontrar atributos e filtrar
                    # DESVANTAGENS: Nao se pode saltar Playwall nem Cpachas, Nao se pode navegar.


from bs4 import BeautifulSoup
import requests

url = 'https://www.apple.com/es/shop/buy-mac/macbook-air/'
headers = {
  'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; +http://www.google.com/bot.html) Chrome/131.0.0 Safari/537.36'
}
response = requests.get(url, headers=headers)

if response.status_code == 200:
  print("Petiçao com Exito")

  soup = BeautifulSoup(response.text, 'html.parser')

  # print(soup.prettify())
  title_tag = soup.title
  if title_tag:
    print(f"Título web é: {title_tag.text}")

  # find price using bs
  price_span = soup.find('span', class_='rc-prices-fullprice')
  if price_span:
    print(f"Preço Producto é: {price_span.text}")

  # find all the prices
  prices_span = soup.find_all(class_='rc-prices-fullprice')
  for price in prices_span:
    print(f"EPreço Producto é: {price.text}")

  # find each product and get the name and the price
  products = soup.find_all(class_='rc-productselection-item')
  for product in products:
    name = product.find(class_="list-title").text
    price = product.find(class_="rc-prices-fullprice").attrs
    print(f"Características do Produto:\n {name}\nPrecio de {price}\n\n")
