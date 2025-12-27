class heroi:
    def __init__(self,nome,idade,tipo):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo
       

        if self.tipo == "mago":
            self.ataque = "magia"
        elif self.tipo == "guerreiro":
            self.ataque = "espada"
        elif self.tipo == "monge":
            self.ataque = "artesmarciais"
        elif self.tipo == "ninja":
            self.ataque = "shuriken"
        else:
            self.ataque = "Ataque desconhecido"
            print("Classe de herói inválida")
    
    def atacar(self):
        print(f"O {self.tipo} atacou usando {self.ataque}")

h1 = heroi("Filipe",15,"mago")
h1.atacar()

h2 = heroi("Robson",9999,"monge")
h2.atacar()