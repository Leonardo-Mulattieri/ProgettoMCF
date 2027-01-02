import numpy as np
from scipy import integrate
import matplotlib.pyplot as plt
import argparse
import random


def FAVx(r ,t , g , m , k):

    """
    r[0] (dipendente da x): posizione sul piano cartesiano
    g = accelerazione di gravità
    m = massa del grave
    k = coefficente attrito viscoso
    r[1](=v) (dipendente da vx) = velocità del grave
    """
        
    drdt = r[1]
    dvdt = (-k/m)*r[1]
    return (drdt , dvdt)

def FAVy(r ,t ,  g , m , k):

    """
    r[0] (dipendente y): posizione sul piano cartesiano
    g = accelerazione di gravità
    m = massa del grave
    k = coefficente attrito viscoso
    r[1] (=v) (dipendente da vy) = velocità del grave
    """

    drdt = r[1]
    dvdt = (-k/m)*r[1] - g
    return (drdt , dvdt)

def FI(x , y , t , g , vx , vy):
    X = x + vx*t
    Y = y + vy*t -0.5*g*t**2
    VX = vx*np.ones(len(t))
    VY = vy -g*t
    return (X,Y, VX , VY)

def tempo_di_volo(y0, vy0, g, m, k, punti=1000):
    # da terra o senza velocità verso l'alto non c'è volo
    if y0 == 0 and vy0 <= 1e-9: #vy0 non == 0 perchè se viene lanciata verso il basso non scatterebbe la verifica 
        return 0.0
    #tempo di volo ideale
    t_max = (vy0 + np.sqrt(vy0**2 + 2*g*y0)) / g
    while True:
        t = np.linspace(0, t_max, punti)
        y = integrate.odeint(FAVy, (y0, vy0), t, args=(g, m, k))[:, 0]
        sotto = t[y < 0]
        if len(sotto) > 0:
            sopra = t[y>=0]
            # media tra l'ultimo punto sopra il terreno e il primo sotto
            return (sopra[-1] + sotto[0]) / 2
        t_max = t_max*2


parser = argparse.ArgumentParser(
    description="Studio del moto parabolico con e senza attrito viscoso.",
    formatter_class=argparse.RawTextHelpFormatter, #per rispettare gli accapo
    usage="EX: python3 %(prog)s -opzione 1 -x0 0 -y0 0 -g 9.81 -m 1 -k 0.1 -modo_velocita 2 -v0 50 -angolo 45\n"
          "Lascia uno spazio tra il nome e il valore")

parser.add_argument("-opzione", type=int, nargs="+", required=True, choices=[1, 2, 3, 4, 5, 6, 7], metavar = "N",
                    #metavar è solo una cosa estetica per evitare di scrivere {1,2,3---} {1,2,3,...}
                    #required = True ci rende obbligatoria la riscrittura del comando di partenza se mancano dati 
                    help="Una o più opzioni, eseguite in ordine:\n"
                         "1 = Grafico della traiettoria reale e ideale\n"
                         "2 = Grafico della velocità reale e ideale\n"
                         "3 = Calcolo dei parametri caratteristici del moto parabolico\n"
                         "4 = Angolo di gittata massima al variare dell'attrito viscoso\n"
                         "5 = Tempo di volo al variare dell'attrito viscoso\n"
                         "6 = Altezza massima al variare dell'attrito viscoso\n"
                         "7 = Monte Carlo: traiettorie e velocità con un dato casuale")
parser.add_argument("-x0", type=float, required=True, help="Posizione iniziale sull'asse x [m] \n")
parser.add_argument("-y0", type=float, required=True, help="Posizione iniziale sull'asse y [m]\n")
parser.add_argument("-g", type=float, required=True, help="Accelerazione di gravità [m/s^2]\n")
parser.add_argument("-m", type=float, required=True, help="Massa del grave [kg]\n")
parser.add_argument("-k", type=float, help="Coefficente d'attrito viscoso per le opzioni 1, 2, 3, 7\n")
parser.add_argument("-modo_velocita", type=int, choices=[1, 2], metavar="N",
                    help="Opzioni 1, 2, 3, 5, 6, 7:\n"
                         "1 = componenti della velocità iniziale con -vx0 e -vy0\n"
                         "2 = modulo e angolo di lancio con -v0 e -angolo\n\n")
parser.add_argument("-vx0", type=float,  help="Velocità iniziale sull'asse x [m/s]\n")
parser.add_argument("-vy0", type=float,  help="Velocità iniziale sull'asse y [m/s]\n")
parser.add_argument("-v0", type=float,  help="Modulo della velocità iniziale - !!serve anche per l'opzione 4!! [m/s]\n")
parser.add_argument("-angolo", type=float, help="Angolo di lancio in gradi [°]\n")
parser.add_argument("-k_min", type=float, help="Valore iniziale del range di k per le opzioni 4, 5, 6\n")
parser.add_argument("-k_max", type=float, help="Valore finale (compreso) del range di k per le opzioni 4, 5, 6\n\n")

parser.add_argument("-casuale", choices=["x0", "y0", "m", "g", "k", "v0", "angolo", "vx0", "vy0"],
                    help="Opzione 7: dato da estrarre tramite l'uso del metodo montecarlo\n\n")
parser.add_argument("-n", type=int, help="Opzione 7: numero di casi\n")
parser.add_argument("-min", type=float, help="Opzione 7: minimo del dato casuale in unità di misura del SI\n")
parser.add_argument("-max", type=float, help="Opzione 7: massimo del dato casuale in unità di misura del SI\n")

args = parser.parse_args()

#Controllo che ci siano tutti i parametri richiesti dalle opzioni scelte
def richiedi(*nomi):
    mancanti = ["-" + n for n in nomi if getattr(args, n) is None]
    if mancanti:
        parser.error("per le opzioni scelte mancano: " + ", ".join(mancanti))

if args.g <= 0 or args.m <= 0 or args.y0 < 0:
    parser.error("servono g > 0, m > 0 e y0 >= 0") #Per come è definita l'eq. differenziale
for valore in (args.k, args.k_min, args.k_max):
    if valore is not None and valore < 0: #if valore is not none serve per evitare che dia errore quando non metto uno dei 3 dati quando NON bisogna metterli
        parser.error("i coefficienti di attrito non possono essere negativi")

if 7 in args.opzione:
    richiedi("casuale", "n", "min", "max", "modo_velocita")
    if args.n < 1 or args.min > args.max:
        parser.error("servono n >= 1 e min <= max")
    if args.casuale in ("g", "m") and args.min <= 0:
        parser.error("per g e m serve min > 0")
    if args.casuale in ("y0", "k", "v0") and args.min < 0:
        parser.error("per y0, k e v0 serve min >= 0")
    if args.casuale in ("vx0", "vy0") and args.modo_velocita != 1:
        parser.error("per vx0 e vy0 usa -modo_velocita 1")
    if args.casuale in ("v0", "angolo") and args.modo_velocita != 2:
        parser.error("per v0 e angolo usa -modo_velocita 2")

for opzione in args.opzione:
    if opzione == 7:
        # il dato casuale non va scritto a mano
        dati = vars(args).copy()
        dati[args.casuale] = args.min
        necessari = ["k", "vx0", "vy0"] if args.modo_velocita == 1 else ["k", "v0", "angolo"]
        mancanti = ["-" + n for n in necessari if dati[n] is None]
        if mancanti:
            parser.error("per l'opzione 7 mancano: " + ", ".join(mancanti))
        continue
    if opzione in (1, 2, 3):
        richiedi("k")
    if opzione in (4, 5, 6):
        richiedi("k_min", "k_max")
    if opzione == 4:
        richiedi("v0")
    else:
        richiedi("modo_velocita")
        if args.modo_velocita == 1:
            richiedi("vx0", "vy0")
            vy_controllo = args.vy0
        else:
            richiedi("v0", "angolo")
            vy_controllo = args.v0*np.sin(np.radians(args.angolo))
        if args.y0 == 0 and vy_controllo <= 1e-9:
            parser.error("nessun volo: con y0 = 0 serve una velocità verticale positiva")

#Opzioni da eseguire, in ordine
for ValoreX in args.opzione:

    if ValoreX == 1:
        
        x0 = float(args.x0)
        y0 = float(args.y0)
        g0 = float(args.g)
        m0 = float(args.m)
        k0 = float(args.k)

        if args.modo_velocita == 1:
            vx0 = float(args.vx0)
            vy0 = float(args.vy0)
        else:
            vx0 = args.v0*np.cos(np.radians(args.angolo))
            vy0 = args.v0*np.sin(np.radians(args.angolo))

        #tempo di volo reale (numerico) e ideale (formula)
        timeR = tempo_di_volo(y0, vy0, g0, m0, k0, 100000)
        timeI = (vy0 + np.sqrt(vy0**2 + 2*g0*y0)) / g0
        time = np.linspace(0, timeR, 1000)
        time_ideale = np.linspace(0, timeI, 1000)

        #Calcolo della funzione integrale
        yinit = (y0 ,vy0)
        xinit = (x0 ,vx0)

        xarr = integrate.odeint(FAVx , xinit , time , args= (g0 , m0 , k0))
        yarr = integrate.odeint(FAVy, yinit , time, args=(g0 , m0 , k0))

        xi,yi,vxi , vyi =  FI(x0,y0,time_ideale,g0,vx0,vy0)

        #: = tutte le righe | 0 = colonna 0
        terreno = yarr[:, 0] >= 0
        terrenoI = yi >= 0

        plt.title('Grafico della traiettoria reale e ideale a confronto', fontsize = 12)
        plt.plot(xi[terrenoI], np.zeros(len(yi[terrenoI])) ,color = 'green', label = ('Terreno di impatto'))
        plt.plot(xarr[terreno, 0],  yarr[terreno, 0], alpha = 1, label = ('Traiettoria reale'))
        plt.plot(xi[terrenoI] , yi[terrenoI], label = ('Traiettoria ideale'))
        plt.legend(fontsize=14)
        plt.xlabel('X $[m]$')
        plt.ylabel('Y $[m]$')
        plt.show()

    elif ValoreX == 2:
        
        x0 = float(args.x0)
        y0 = float(args.y0)
        g0 = float(args.g)
        m0 = float(args.m)
        k0 = float(args.k)

        if args.modo_velocita == 1:
            vx0 = float(args.vx0)
            vy0 = float(args.vy0)
        else:
            vx0 = args.v0*np.cos(np.radians(args.angolo))
            vy0 = args.v0*np.sin(np.radians(args.angolo))

        #tempo di volo reale (numerico) e ideale (formula)
        timeR = tempo_di_volo(y0, vy0, g0, m0, k0, 100000)
        timeI = (vy0 + np.sqrt(vy0**2 + 2*g0*y0)) / g0
        time = np.linspace(0, timeR, 1000)
        time_ideale = np.linspace(0, timeI, 1000)

        #Calcolo della funzione integrale
        yinit = (y0 ,vy0)
        xinit = (x0 ,vx0)

        xarr = integrate.odeint(FAVx , xinit , time , args= (g0 , m0 , k0))
        yarr = integrate.odeint(FAVy, yinit , time, args=(g0 , m0 , k0))

        xi,yi,vxi , vyi =  FI(x0,y0,time_ideale,g0,vx0,vy0)

        #: = tutte le righe | 0 = colonna 0
        terreno = yarr[:, 0] >= 0
        terrenoI = yi >= 0

        plt.title('Grafico della variazione della velocità reale e ideale nel tempo', fontsize = 12)
        plt.plot(time[terreno], np.sqrt(xarr[terreno , 1]**2 + yarr[terreno, 1]**2), label=('Velocità reale'))
        plt.plot(time_ideale[terrenoI] , np.sqrt(vxi[terrenoI]**2 + vyi[terrenoI]**2), label = 'Velocità ideale' )
        plt.yscale('log')
        plt.legend(fontsize=14)
        plt.xlabel('Tempo $[s]$')
        plt.ylabel('V $[m/s]$')
        plt.show()

    elif ValoreX == 3:

        x0 = float(args.x0)
        y0 = float(args.y0)
        g0 = float(args.g)
        m0 = float(args.m)
        k0 = float(args.k)

        if args.modo_velocita == 1:
            vx0 = float(args.vx0)
            vy0 = float(args.vy0)
        else:
            vx0 = args.v0*np.cos(np.radians(args.angolo))
            vy0 = args.v0*np.sin(np.radians(args.angolo))

        #tempo di volo reale (numerico) e ideale (formula)
        timeR = tempo_di_volo(y0, vy0, g0, m0, k0, 100000)
        timeI = (vy0 + np.sqrt(vy0**2 + 2*g0*y0)) / g0
        time = np.linspace(0, timeR, 1000)
        time_ideale = np.linspace(0, timeI, 1000)

        #Calcolo della funzione integrale
        yinit = (y0 ,vy0)
        xinit = (x0 ,vx0)

        xarr = integrate.odeint(FAVx , xinit , time , args= (g0 , m0 , k0))
        yarr = integrate.odeint(FAVy, yinit , time, args=(g0 , m0 , k0))

        xi,yi,vxi , vyi =  FI(x0,y0,time_ideale,g0,vx0,vy0)

        #: = tutte le righe | 0 = colonna 0
        terreno = yarr[:, 0] >= 0
        terrenoI = yi >= 0

        #tempo di volo reale e ideale
        tR = timeR
        tI = timeI

        #Gittata reale e ideale
        GR = np.max(xarr[terreno,0]) -x0
        GI = vx0*tI

        #altezza massima reale e ideale
        hmR = np.max(yarr[terreno,0])
        hmI = y0 + max(vy0, 0)**2 / (2*g0)

        titolo = f"{'                        ':<30}{'Con attrito':<22} | {'Senza attrito':<22}"
 
        print(titolo)
        print("-"*len(titolo))
        print(f"{'[Gittata [m] ] :':<30}{GR:<22} | {GI:<22}")
        print(f"{'[Altezza massima raggiunta [m]] :':<30}{hmR:<22} | {hmI:<22}")
        print(f"{'[Tempo di volo [s]] :':<30}{tR:<22} | {tI:<22}")

    elif ValoreX == 4:
        
        x0 = float(args.x0)
        y0 = float(args.y0)
        g0 = float(args.g)
        m0 = float(args.m)
        VELOCITAINIZIALE = float(args.v0)

        print("Calcolo in corso, può richiedere un po' di tempo...")
        k0 = np.linspace(args.k_min, args.k_max, 100)

        MA = np.empty(0)
        for i in np.arange(len(k0)):
            gmf = 0
            af = 0

            for ang in np.linspace(0, 1.57 , 90):
                vx0 = VELOCITAINIZIALE*np.cos(ang)
                vy0 = VELOCITAINIZIALE*np.sin(ang)

                tR = tempo_di_volo(y0, vy0, g0, m0, k0[i])
                if tR == 0:
                    continue

                #Gittata reale: posizione x all'istante di atterraggio
                xarr = integrate.odeint(FAVx , (x0, vx0) , np.linspace(0, tR, 2) , args= (g0 , m0 , k0[i]))
                GR = xarr[-1, 0] - x0
                if GR > gmf:
                    gmf = GR
                    af = ang

            MA = np.append(MA , af)

        plt.title("Grafico della variazione dell'angolo della gittata massima al variare della costante di attrito viscoso", fontsize = 12)
        plt.plot(k0, MA, color = 'red', label = "Con attrito dell'aria")
        plt.ylabel('Angolo $[rad]$')
        plt.xlabel('Coefficenti di attrito viscoso')
        plt.show()

    elif ValoreX == 5:
       
        x0 = float(args.x0)
        y0 = float(args.y0)
        g0 = float(args.g)
        m0 = float(args.m)

        if args.modo_velocita == 1:
            vx0 = float(args.vx0)
            vy0 = float(args.vy0)
        else:
            vx0 = args.v0*np.cos(np.radians(args.angolo))
            vy0 = args.v0*np.sin(np.radians(args.angolo))

        print("Calcolo in corso, può richiedere un po' di tempo...")
        k0 = np.linspace(args.k_min, args.k_max, 10000)[::4]

        MTV = np.empty(0)
        for i in np.arange(len(k0)):
            tR = tempo_di_volo(y0, vy0, g0, m0, k0[i])
            MTV = np.append(MTV , tR)

        plt.title("Grafico della variazione del tempo di volo al variare della costante di attrito viscoso", fontsize = 12)
        plt.plot(k0, MTV, color = 'green')
        plt.ylabel('Tempo di volo del grave $[s]$')
        plt.xlabel('Coefficente di attrito viscoso')
        plt.show()

    elif ValoreX == 6:
        
        x0 = float(args.x0)
        y0 = float(args.y0)
        g0 = float(args.g)
        m0 = float(args.m)

        if args.modo_velocita == 1:
            vx0 = float(args.vx0)
            vy0 = float(args.vy0)
        else:
            vx0 = args.v0*np.cos(np.radians(args.angolo))
            vy0 = args.v0*np.sin(np.radians(args.angolo))

        print("Calcolo in corso, può richiedere un po' di tempo...")
        k0 = np.linspace(args.k_min, args.k_max, 10000)[::4]

        MTV = np.empty(0)
        for i in np.arange(len(k0)):
            tR = tempo_di_volo(y0, vy0, g0, m0, k0[i])
            time = np.linspace(0, tR, 1000)
            yarr = integrate.odeint(FAVy, (y0, vy0), time, args=(g0 , m0 , k0[i]))

            #altezza massima reale
            MTV = np.append(MTV , np.max(yarr[:, 0]))

        plt.title("Grafico della variazione dell'altezza massima al variare della costante di attrito viscoso", fontsize = 12)
        plt.plot(k0, MTV, color = 'blue')
        plt.ylabel('Altezza massima raggiunta dal grave $[m]$')
        plt.xlabel('Coefficente di attrito viscoso')
        plt.show()

    elif ValoreX == 7:
        
        fig, ax = plt.subplots(2, 1, figsize=(9, 8))
        colori = plt.cm.viridis #scala di colori dal viola al giallo
        scala = plt.Normalize(args.min, args.max) #distribuisce i colori tra i vari elementi

        for i in range(args.n):
            # copia dei dati, con quello scelto estratto a caso
            dati = vars(args).copy() #fa una copia per evitare di modificare i dati per le altre opzioni se le svolgo contemoraneamente, lo fa per tutti gli n senza toccare i veri dati
            valore = random.uniform(args.min, args.max)
            dati[args.casuale] = valore

            if args.modo_velocita == 1:
                vx0, vy0 = dati["vx0"], dati["vy0"]
            else:
                vx0 = dati["v0"]*np.cos(np.radians(dati["angolo"]))
                vy0 = dati["v0"]*np.sin(np.radians(dati["angolo"]))
            x0, y0, g0, m0, k0 = (dati[n] for n in ("x0", "y0", "g", "m", "k"))

            tR = tempo_di_volo(y0, vy0, g0, m0, k0)
            if tR == 0:
                continue  # nessun volo per questo caso
            time = np.linspace(0, tR, 1000)
            xarr = integrate.odeint(FAVx, (x0, vx0), time, args=(g0, m0, k0))
            yarr = integrate.odeint(FAVy, (y0, vy0), time, args=(g0, m0, k0))

            ax[0].plot(xarr[:, 0], yarr[:, 0], color=colori(scala(valore)), alpha=0.7)
            ax[1].plot(time, np.sqrt(xarr[:, 1]**2 + yarr[:, 1]**2), color=colori(scala(valore)), alpha=0.7)

        ax[0].set_title(f"Monte Carlo: {args.n} casi con {args.casuale} casuale")
        ax[0].set_xlabel("x $[m]$")
        ax[0].set_ylabel("y $[m]$")
        ax[1].set_xlabel("Tempo $[s]$")
        ax[1].set_ylabel("Velocità $[m/s]$")
        fig.colorbar(plt.cm.ScalarMappable(norm=scala, cmap=colori), ax = ax, label=args.casuale)
        plt.show()
