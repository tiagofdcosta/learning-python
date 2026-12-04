            # REQUEST API
    # API = Interface de Programaçao de Aplicaçoes, é im intermediario que permite que 2 programas conversem entre si, seguindo regras pre.definidas.
    # Como fazer petiçoes a APIs com Python, sem e com dependencias


    # SEM DEPENDENCIAS (formula mais manual, nativa)
import urllib.request
import json

# api_posts = "https://jsonplaceholder.typicode.com/posts"

# try:
#     response = urllib.request.urlopen(api_posts)                    # abrir URL
#     data = response.read()                                          # le os dados binarios
#     json_data = json.loads(data.decode("utf-8"))                    # decodificar os datos em JSON
#     print(json_data)
#     response.close()                                               # fechar a janela url depois de retirar os dados
# except urllib.error.URLError as e:
#     print(f"Erro ao Solicitar URL: {e}")



        # COM DEPENDENCIA (requests)
            # ----- GET -----
import requests                                 # instalar no terminal: pip3 install requests --break-system-packages (MacOS)

# print("\nGET:")
# api_posts = "https://jsonplaceholder.typicode.com/posts"
# response = requests.get(api_posts)
# json = response.json()
# print(json[0])                          # aceder aos dados na posicao 0


            # ----- POST ----- 
import requests                                 # instalar no terminal: pip3 install requests --break-system-packages

        # 1. Com Variaveis
# print("\nPOST:")
# api_posts = "https://jsonplaceholder.typicode.com/posts"
# input = {
#     "title": "Tiago",
#     "body": "board",
#     "userId": 16
# }
# response = requests.post(api_posts, json=input)

        # 2. Sem Variaveis
# response = requests.post("https://jsonplaceholder.typicode.com/posts",
#                           json= {
#                                "title": "Tiago",
#                                   "body": "board",
#                                   "userId": 16
#                           })

# print(response.json())

# print(response.status_code)                         # verificar o estado. Se esta bem = 201



        # Teste se a pagina de Requests é Invalida:
# try:
#     response = requests.post("https://jsonplaceholder.typicode.co",     #URL errado
#                             json= {
#                                 "title": "Tiago",
#                                     "body": "board",
#                                     "userId": 16
#                             })

#     print(response.json())
# except requests.exceptions.RequestException as e:
#     print(f"Erro ao Solicitar: {e}")                       # Assim dira qual o erro sem rebentar o programa



                # ----- PUT: Substituiçao Completa -----
# print("\nPUT:")
# try:
#     response = requests.put("https://jsonplaceholder.typicode.com/posts/1",     #URL errado
#                             json= {
#                                 "title": "Tiago",
#                                 "body": "Board",
#                                 "userId": 1,
#                             })

#     print(response.status_code)                                         # 200-399 se esta correto   |   404 pq nao existe o id: 1
# except requests.exceptions.RequestException as e:
#     print(f"Erro ao Solicitar: {e}")   



                    # ----- PATCH: Atualizaçao Parcial -----
print("\nPATCH:")
try:
    response = requests.patch("https://jsonplaceholder.typicode.com/posts/1",     #URL errado
                            json= {
                                "title": "New Title"
                            })

    print(response.status_code)   
    if response.ok:
        print(response.json())                                      # 200 se esta correto   |   404 pq nao existe o id: 1
except requests.exceptions.RequestException as e:
    print(f"Erro ao Solicitar: {e}")   