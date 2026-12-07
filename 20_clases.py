                    # CLASSES
    # AS classes sao modelos para criar objetos. Um objeto é uma instancia de uma classe.
    # Permite agrupar dados (atributos ou propriedades) e funçoes (metodos) num so lugar.

# Exemplo Basico:

class car:
    # atributo e clase
    tipo = "veiculo de 4 rodas"             # igual para todos

    # Metodo especial que é o que constroi o objeto
    # Chamar-se automaticamente este metodo quando crias a instancia

    def __init__(self, marca, modelo, cor):          # self refere-se a si mesmo
        #atributos da instancia. Cada objeto tera atributos diferentes
        self.marca = marca
        self.modelo = modelo
        self.cor = cor

    def arrancar(self):
        print(f"O carro {self.marca} {self.modelo} arrancou!")



my_car = car("Toyota", "Corolla", "Amarelo")
my_car.arrancar()
print(my_car.tipo)                                  # mesmo tipo nos 2 carros. definido inicialmente pela variavel

other_car = car("Ford", "Fiesta", "Azul")
other_car.arrancar()
print(other_car.tipo)

# Encapsulaçao: oculpa os detalhes internos de uma classe e expoe so o interface publico


