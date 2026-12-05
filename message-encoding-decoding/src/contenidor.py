class Contenidor:
    def __init__(self):
        self._diccionari = {}
        
    def afegeix(self,identificador,element):
        self._diccionari[identificador] = element
   
    def mida(self):
        return len(self._diccionari)
   
    def itera(self):
        return iter(sorted(self._diccionari.items()))
    
    def existeix(self,identificador):
        return (identificador in self._diccionari.keys())
    
    def valor(self,identificador):
        return self._diccionari[identificador]

    
class Missatges(Contenidor):
    def esborra_missatge(self,identificador):
        self._diccionari.pop(identificador) 
    
class Reixetes(Contenidor):
    pass

class Patrons(Contenidor):
    pass
