from pytokr import item, items
from arbre_binari import ArbreBinari

class Patro(ArbreBinari):
    # Aquest codi està millor explicat a l'informe
    def __init__(self, valor=None):
        super().__init__(valor)
        
        
    def llegeix(self):
        valor = item()
        if valor == "-1":
            return None
        
        self.modificar_valor_arrel(int(valor))
        
        esq = Patro()
        esq = esq.llegeix()
        if esq is not None:
            self.modificar_fill_esq(esq)
        
        dre = Patro()
        dre = dre.llegeix()
        if dre is not None:
            self.modificar_fill_dre(dre)

        return self
        

    def escriu(self):
        # Es defineix una funció auxiliar per escriure recursuvament l'arbre
        def escriu_rec(node):
            if node.buit():
                return "()"
            esq = escriu_rec(node.fill_esq())
            dre = escriu_rec(node.fill_dre())
            # Retorna un string (valor_node_arrel fill_esq fill_dre)
            return "(" + str(node.valor_arrel()) + str(esq) + str(dre) + ")"
        # Imprimeix per pantalla l'string sencer
        print(escriu_rec(self))


    def __crear_mosaic(self, arbre_text, node_patro=None):
        # Es fa el mètode recursiu per crear un mosaic a partir d'un arbre (missatge) i el patró
        # Si no es dona un patró, s'usa l'arbre actual; si l'arbre (missatge) és buit, es retorna un arbre buit
        if node_patro is None:
            node_patro = self
        if arbre_text.buit():
            return ArbreBinari()
        # Es crea un node arrel amb el valor del patró actual
        arrel_mosaic = ArbreBinari(node_patro.valor_arrel())
        # Es processa nomes els fills si existeixen en l'arbre del missatge
        if not arbre_text.fill_esq().buit():
            # Si existeix el fill esquerre de l'abre
            if not node_patro.fill_esq().buit():
                # Si també el patró en té, s'utilitza
                fill_esq = self.__crear_mosaic(arbre_text.fill_esq(), node_patro.fill_esq())
            else:
                fill_esq = self.__crear_mosaic(arbre_text.fill_esq(), self)
            # S'assigna el resultat com a fill esquerre
            arrel_mosaic.modificar_fill_esq(fill_esq)
        
        if not arbre_text.fill_dre().buit():
            # Si existeix el dret, es fa el mateix que amb l'esquerre però amb respecte el dret
            if not node_patro.fill_dre().buit():
                fill_dre = self.__crear_mosaic(arbre_text.fill_dre(), node_patro.fill_dre())
            else:
                fill_dre = self.__crear_mosaic(arbre_text.fill_dre(), self)
            arrel_mosaic.modificar_fill_dre(fill_dre)
        return arrel_mosaic


    # Es defineix un mètode privat per convertir el text en un arbre binari recursivament
    def __crear_arbre_missatge(self,text):
        if len(text) == 0:
            # Si no hi ha res, es retorna un arbre buit
            return ArbreBinari()
        # Cada caràcter és un node
        nodes = [ArbreBinari(c) for c in text]
        for i in range(len(nodes)):
            esq = 2 * i + 1
            dre = 2 * i + 2
            if esq < len(nodes):
                nodes[i].modificar_fill_esq(nodes[esq])
            if dre < len(nodes):
                nodes[i].modificar_fill_dre(nodes[dre])
        return nodes[0]
    
    # Es defineix un altre mètode privar per comprovar que els missatges i blocs són vàlids
    def __valid(self, missatge, b):
        return (len(missatge) > 0) and (b > 0)


    def __tractament_blocs(self, missatge, b, f):
        blocs = [missatge[i: (i + b)] for i in range(0, len(missatge), b)]
        resultat = ""
        for bloc in blocs:
            arbre_text = self.__crear_arbre_missatge(bloc)
            arbre_mosaic = self.__crear_mosaic(arbre_text, self)
            valors_mosaic = arbre_mosaic.nivells()[:len(bloc)]
            for c, d in zip(bloc, valors_mosaic):
                caracter = f(c,d)
                resultat += chr(caracter)
        return resultat


    def codifica(self, missatge, b):
        if not self.__valid(missatge,b):
            # Si el missatge és buit o el bloc és 0 o menys (invàlid), retorna una string buida
            return ""

        # S'usa lambda per definir la funció de codificació donada
        return self.__tractament_blocs(missatge, b, lambda c,d: 32 + (ord(c) + d - 32) % 95)


    def decodifica(self, missatge, b):
        if not self.__valid(missatge,b):
            # Si el missatge és buit o el bloc és 0 o menys (invàlid), retorna una string buida
            return ""
        
        # S'usa lambda per definir la funció de codificació donada
        return self.__tractament_blocs(missatge, b, lambda c,d: (ord(c) - d - 32) % 95 + 32)