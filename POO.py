'''class Aluno():
    
    def __init__(self, nome, idade, sexo, nota):
        self.nome= nome
        self.idade= idade
        self.sexo= sexo
        self.nota= nota
    
    def falar_nota(self):
        return print("Olá eu sou %s, de idade: %d e nota: %f "% (self.nome, self.idade, self.nota))
    def notas(self):
        if self.nota >=7:
            return print("passou safado")
        else:
            return print("reprovo puto")
aluno1= Aluno('Lucas', 17, 'Macho-cado',10)
aluno1.falar_nota()
aluno1.notas()'''
 
class Animaus():
    def __init__(self, animal, especie, habitat, localizacao, pernas, rabo, asas, QI, branquias  ):
        self.animal =  animal
        self.especie= especie
        self. habitat =  habitat
        self. localizacao =  localizacao
        self. pernas =  pernas
        self. rabo =  rabo
        self.asas = asas
        self.QI = QI
        self.branquias = branquias

    def verificacao(self):
        if self.asas == True:
            return print('seu animal é voador')
        elif self.branquias == True:
            return print('seu animal é aquatico')
        else:
            return print('seu animal é terrestre')




