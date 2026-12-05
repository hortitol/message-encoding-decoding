from pytokr  import item, items

from contenidor  import Missatges, Reixetes, Patrons
from reixeta     import Reixeta
from patro       import Patro


# Lectura missatges inicials
missatges = Missatges()

mi = int(item())
for _ in range(mi):
    ident    = item()
    missatge = input()
    missatges.afegeix(ident,missatge)

    
# Lectura reixetes inicials: Se'ns garanteix que aquestes són correctes i vàlides
# (no cal comprovar-ho)
reixetes = Reixetes()

ri = int(item())
for ident in range(1,ri+1):
    r = Reixeta()
    r.llegeix()
    reixetes.afegeix(ident,r)     

    
# Lectura patrons inicials
patrons = Patrons()

pi = int(item())
for ident in range(1,pi+1):
    p = Patro()
    p.llegeix()
    patrons.afegeix(ident,p)        

    
# Ja hem inicialitzat les missatges, reixetes i patrons inicials...

instruccio = item()
while instruccio != 'fi':
    
    if   instruccio == 'nou_missatge' or instruccio == 'nm':
        ident    = item()   # llegeixo una línia de text: Identificador
        print("#",instruccio," ",ident,sep='')
        missatge = input()   # llegeixo una línia de text: Missatge
        if missatges.existeix(ident):
            print("error: ja existeix un missatge amb aquest identificador")
        else:
            missatges.afegeix(ident,missatge)
            num = missatges.mida()
            print(num)

    elif instruccio == 'nova_reixeta' or instruccio == 'nr':
        print("#",instruccio,sep='')
        r = Reixeta()
        status = r.llegeix()
        if status == 1:
            num = reixetes.mida()
            reixetes.afegeix(num+1,r)
            print(num+1)
        else:
            if status == -1:
                print("error: la reixeta amb els seus girs no cobreix totes les posicions")
            elif status == -2:
                print("error: dimensions incorrectes de la reixeta")

    elif instruccio == 'nou_patro' or instruccio == 'np':
        print("#",instruccio,sep='')
        p = Patro()
        p.llegeix()
        num = patrons.mida()
        patrons.afegeix(num+1,p)        
        print(num+1)
        
    elif instruccio == 'esborra_missatge' or instruccio == 'em':
        ident    = item()   # llegeixo una línia de text: Identificador
        print("#",instruccio," ",ident,sep='')
        if not missatges.existeix(ident):
            print("error: el missatge no existeix")
        else:
            missatges.esborra_missatge(ident)
            num = missatges.mida()
            print(num)

    elif instruccio == 'llista_missatges' or instruccio == 'lm':
        print("#",instruccio,sep='')
        for k,v in missatges.itera():
            print(k)
            print('"',v,'"',sep='')
            
    elif instruccio == 'llista_reixetes' or instruccio == 'lr':
        print("#",instruccio,sep='')
        for ident,r in reixetes.itera():
            print('Reixeta ',ident,':',sep='')
            r.escriu()
        
    elif instruccio == 'llista_patrons' or instruccio == 'lp':
        print("#",instruccio,sep='')
        for ident,p in patrons.itera():
            print('Patró ',ident,':',sep='')
            p.escriu()
        
    elif instruccio == 'codifica_amb_reixeta' or instruccio == 'cr':
        idreix   = int(item())
        print("#",instruccio," ",idreix,sep='')
        missatge = input()   # llegeixo una línia de text: Missatge
        if not reixetes.existeix(idreix):
            print("error: la reixeta no existeix")
        else:
            r = reixetes.valor(idreix)
            m = r.codifica(missatge)
            print('"',m,'"',sep='')
            
    elif instruccio == 'codifica_amb_reixeta_guardat' or instruccio == 'crg':
        ident    = item()   
        idreix   = int(item())
        print("#",instruccio," ",ident," ",idreix,sep='')
        if not missatges.existeix(ident):
            print("error: el missatge no existeix")
        else:
            if not reixetes.existeix(idreix):
                print("error: la reixeta no existeix")
            else:
                m  = missatges.valor(ident)
                r  = reixetes.valor(idreix)
                mx = r.codifica(m)
                print('"',mx,'"',sep='')
            
    elif instruccio == 'decodifica_amb_reixeta' or instruccio == 'dr':
        idreix   = int(item())
        print("#",instruccio," ",idreix,sep='')
        missatge = input()   # llegeixo una línia de text: Missatge xifrat
        if not reixetes.existeix(idreix):
            print("error: la reixeta no existeix")
        else:
            r = reixetes.valor(idreix)
            if not r.valid(missatge):
                print("error: la mida del missatge és inadeqüada per a la reixeta")
            else:
                m = r.decodifica(missatge)
                print('"',m,'"',sep='')
            
    elif instruccio == 'codifica_amb_patro' or instruccio == 'cp':
        idpat   = int(item())
        b       = int(item())
        print("#",instruccio," ",idpat," ",b,sep='')
        missatge = input()   # llegeixo una línia de text: Missatge
        if not patrons.existeix(idpat):
            print("error: el patró no existeix")
        else:
            p = patrons.valor(idpat)
            m = p.codifica(missatge,b)
            print('"',m,'"',sep='')
            
    elif instruccio == 'codifica_amb_patro_guardat' or instruccio == 'cpg':
        ident   = item()   
        idpat   = int(item())
        b       = int(item())
        print("#",instruccio," ",ident," ",idpat," ",b,sep='')
        if not missatges.existeix(ident):
            print("error: el missatge no existeix")
        else:
            if not patrons.existeix(idpat):
                print("error: el patró no existeix")
            else:
                m  = missatges.valor(ident)
                p  = patrons.valor(idpat)
                mx = p.codifica(m,b)
                print('"',mx,'"',sep='')
                
    elif instruccio == 'decodifica_amb_patro' or instruccio == 'dp':       
        idpat   = int(item())
        b       = int(item())
        print("#",instruccio," ",idpat," ",b,sep='')
        missatge = input()   # llegeixo una línia de text: Missatge xifrat
        if not patrons.existeix(idpat):
            print("error: el patró no existeix")
        else:
            p = patrons.valor(idpat)
            m = p.decodifica(missatge,b)
            print('"',m,'"',sep='')
                
    instruccio = item()
