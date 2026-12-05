from pytokr import item

class Reixeta:
    def __init__(self):
        # A l'inicialitzar tot és buit, i les rotacions possibles son 0, 90, 180 i 270º
        self._n = 0
        self._k = 0
        self._forats = {}
        self._rotacions = [0, 90, 180, 270]
    

    def __rota(self, rotacio): #90, 180, 270
        forats_rotats = []
        # Inicialment no hi ha forats rotats

        for i, j in self._forats[rotacio - 90]:
                # Per cada forat d'una rotació, es giren 90º aplicant les fórmules següents i
                # s'afegeixen a la llista de forats girats 90º respecte els 'rotació-90'º anteriors
                forats_rotats.append((self._n + 1 - j, i))
        
        forats_rotats.sort() # Abans d'afegir les noves posicions dels forats rotats, les ordenem
        self._forats[rotacio] = forats_rotats   # Finalment, s'afegeix al diccionari de forats la llista amb 
                                                # les posicions rotades X graus respecte les inicials amb la clau X
    

    def valid(self, missatge):
        # El missatge serà vàlid per decodificar si cap SENCER en un número enter de reixetes.
        # En altre cas serà invàlid, ja que voldrà dir que hi ha caselles de la reixeta a les que
        # no li correspon cap caràcter.
        return len(missatge) % (self._n ** 2) == 0


    def llegeix(self):
        # Es llegeixen totes les linies i "s'inicialitzen" de nou, amb les dades correctes, les variables.
        self._n = int(item())
        self._k = int(item())
        self._forats[0] = [] # Primer s'afegeixen les posicions sense rotar dels forats

        for _ in range(self._k):
            i = int(item())
            j = int(item())
            self._forats[0].append((i, j))
        self._forats[0].sort() # Ordeno les posicions dels forats

        # Comprovacions de validesa de les reixetes
        if (4 * self._k) != (self._n ** 2):
            # En cas que la reixeta no compleixi que els forats un cop rotats tots els cops han  d'omplir
            # tota la reixeta, retorna un error -2
            return -2
        
        totes_les_posicions = self._forats[0][:]    # Fem una còpia superficial de la llista de les posicions inicials
                                                    # per no modificar l'orignal

        for rotacio in self._rotacions[1:]:
            # Es generen les rotacions de 90, 180 i 270º dels forats i s'afegeixen al diccionari de les posicions dels forats
            self.__rota(rotacio)
            # I per cadascuna de les rotacions, excepte les posicions inicials dels forats
            for posicio in self._forats[rotacio]:
                # Per cadascuna de les posicions rotades que s'acaben d'afegir al diccionari
                if posicio in totes_les_posicions:
                    # Si ja hi és a la llista, retorna un error, ja que vol dir que coincideix amb una posició
                    # d'una altra rotació
                    return -1
                # Si no hi és, l'afegeixo per evitar que es torni a repetir
                totes_les_posicions.append(posicio)
                
        # Si és vàlida, retorna 1, no hi ha hagut cap error
        return 1


    def escriu(self):
        # Primer imprimeix tant la "mida" de la reixeta com el número de forats que té per rotació
        print(self._n, self._k, sep=' ')
        # Després, per cada rotació, que s'imprimeixen en diferents files, s'imprimeixen en la mateixa fila 
        # les posicions, que ja hi són ordenades, amb el format observat (i,j) (i,j) ...
        for rotacio in self._rotacions:
            for i,j in self._forats[rotacio]:
                print('(', i,',',j,')', sep='',end=' ')
            print()


    def codifica(self, missatge):
        if len(missatge) == 0:
            # Si el missatge és buit, retorna una string buida
            return ""
        caracters_per_reixeta = self._n ** 2
        missatge_codificat = [] # Tot el missatge codificat
        index = 0
        while index < len(missatge):
            # Mentre no hagi acabat de llegir el missatge
            
            bloc = missatge[index:(index + caracters_per_reixeta)]
            # A la reixeta només hi caben n^2 caràcters, pel que si és més llarg, s'han d'usar més reixetes. 
            # El missatge es divideix en fragments de mida n^2 (blocs), i cada tros del missatge es codifica per separat.
            
            if len(bloc) < caracters_per_reixeta:
                # En cas que el fragment no cobreixi una reixeta sencera, aquest s'omple amb espais fins que ho faci
                bloc += ' ' * (caracters_per_reixeta - len(bloc))
            
            bloc_codificat = [] # Fragment del missatge codificat
            caracter = 0
            
            for rotacio in self._rotacions: 
                # Per cada rotació de la reixeta   
                for posicio in self._forats[rotacio]:
                    # I per cada posició en aquesta rotació, es van creant tuples amb la posició on li correspon anar
                    # a cada caràcter del fragment del missatge i el propi caràcter, i s'afegeixen a la llista 
                    # bloc_codificat
                    bloc_codificat.append(((posicio),bloc[caracter]))
                    caracter += 1
            # Després aquest bloc codificat s'afegeix, ordenat per les posicions de les tuples, al missatge sencer 
            # codificat
            missatge_codificat.append(''.join([caracter for _,caracter in sorted(bloc_codificat)]))
            
            # Es miren la resta de caràcters, si hi ha, que no han cabut a la reixeta
            index += caracters_per_reixeta

        # Finalment, el missatge sencer codificat és retornat com a string
        return ''.join(missatge_codificat)


    def decodifica(self, missatge):
        if len(missatge) == 0:
            # Si el missatge és buit, retorna una string buida
            return ""
        caracters_per_reixeta = self._n ** 2
        missatge_decodificat = [] # Tot el missatge decodificat
        index = 0
        while index < len(missatge):
            # Mentre no hagi acabat de llegir el missatge

            bloc = missatge[index:(index+caracters_per_reixeta)]
            # A la reixeta només hi caben n^2 caràcters, pel que si és més llarg, s'han d'haver usat més reixetes. 
            # El missatge es divideix en fragments de mida n^2 (blocs), i cada tros del missatge es decodifica per separat.

            missatge_codificat = {} # Primer creo un diccionari on posaré com a claus les posicions i com a valors
            # els caràcters que hi ha en aquestes

            caracter = 0
            for i in range(1, self._n + 1):
                for j in range(1, self._n + 1):
                    # Guardo al diccionari la posició dels caràcters 
                    missatge_codificat[(i, j)] = bloc[caracter]
                    caracter += 1

            bloc_decodificat = [] # Tros del missatge, decodificat

            for rotacio in self._rotacions:
                # Per cada rotació de la reixeta
                for posicio in self._forats[rotacio]:
                    # I cada forat d'aquesta rotació, miro el caràcter que hi ha
                    # en aquesta posició i l'afegeixo al bloc decodificat
                    bloc_decodificat.append(missatge_codificat[posicio])
            
            # Afegeixo el fragment al missatge decodificat
            missatge_decodificat.append(''.join(bloc_decodificat))

            # Continuo mirant els altres fragments, altres caràcters, si hi queden
            index += caracters_per_reixeta

        # Retorno el missatge sencer decodificat com a string 
        return ''.join(missatge_decodificat)
