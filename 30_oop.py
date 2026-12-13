                    # OOP
"""
    Programaçao orientads a onjetos. Organizar codigo em objetos que juntam atributos e metodos.
    Um objeto é uma instancia de uma classe. Uma classe é um modelo para criar objetos.
    Pode ter Atributos e Metodos dentro de uma classe. Atributos = caracteristicas do objeto. Metodos = funçoes que o objeto pode realizar.
    Exemplo: Classe = Carro. Atributos = cor, modelo, marca.
            Metodos = ligar, desligar, acelerar, frear.
"""

                # EXEMPLO 1
class Car:
    def __init__(self, seats):
        self.seats = seats

    def enter_race_mode(self):
        self.seats = 2

my_car = Car(5)   # (= my_car.seats = 5)                          # a class Car tem 5 seats
my_car.enter_race_mode()  



                # EXEMPLO 2
class User:                                 # As inicias do nome da class dever ser em maiusculas (Ex: ComantoTv, StreamingPlatform)
    #pass                                   # pass depois da class mas antes de inicializar a class (avançar com a leitura do codigo sem dar erro)
    def __init__(self, id, username):      # __init__ = metodo para inicializar a classe      # self = referencia a instancia da classe     Parametros = id, username...
        self.id =  id                      # self : definir parametros como atributos da classe.
        self.username = username
        self.followers = 0                  # nao é um parametro da classe.               
        self.following = 0

    def follow(self, user):                            # user = parametro da funçao follow
        user.followers += 1                # user.followers = atributo da classe User
        self.following += 1                # self.following = atributo da classe User




user_1 = User("001", "Tiago")             
user_2 = User("002", "Costa")
print(user_1.username)                    

user_1.follow(user_2)  
print(user_1.followers)
print(user_1.following)      
print(user_2.followers)
print(user_2.following)                



#     # EXEMPLO 3: sem OOP
# vendedor = "Tiago"
# vendas = 100
# objetivo = 250
# if vendas >= objetivo:
#     print(f"Objetivo {objetivo} foi alcançado pelo {vendedor} com vendas = {vendas}")
# else:
#     print(f"O objetico de {objetivo} nao foi alcançado. Vendas = {vendas}")

#     # EXEMPLO 3:com OOP
# class Vendedor:                                     # Vendedor = nome da classe
#     def __init__(self, nome, vendas, objetivo):     # nome, vendas, objettivo = Atributos da classe
#         self.nome = nome
#         self.vendas = vendas
#         self.objetivo = objetivo


#     def objetivo_alcançado(self):                   # objetivo_alcançado = metodo da classe
#         if self.vendas >= self.objetivo:
#             print(f"Objetivo {self.objetivo} foi alcançado pelo {self.nome} com vendas = {self.vendas}")
#         else:
#             print(f"O objetico de {self.objetivo} nao foi alcançado. Vendas = {self.vendas}")


# vendedor_1 = Vendedor("Tiago", 100, 250)
# vendedor_1.objetivo_alcançado()

# vendedor_2 = Vendedor("Maria", 300, 250)
# vendedor_2.objetivo_alcançado()
