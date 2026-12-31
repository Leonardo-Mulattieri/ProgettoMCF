Il programma "progetto.py" permette di studiare il moto parabolico affetto dall'attrito viscoso dell'aria (anche rispetto ad un moto in assenza di attrito)

Come prima cosa, da terminale, scrivere "python3 progetto.py -h" oppure "python3 progetto.py --help". 
Questa riga di comando permette di leggere le varie opzioni disponibili e cosa fa ognuna di esse.

La prima riga dopo aver scritto il comando sopra citato (usage: EX: ... ) è un esempio di come può essere utilizzato il programma.

Per usare il programma in maniera corretta bisogna scrivere su un'unica riga quali studi svolgere e quali dati sono stati scelti.

1) Scrivere "python3 progetto.py"
2) Scrivere "-opzione N":  N è un numero che va da 1 a 7. In base al numero scelto verrà svolto un determinato studio.
   E' possibile svolgere piu studi contemporaneamente tramite la scrittura "-opzione N M K ..." con M e K ecc... sempre valori da 1 a 7.
3) Scrivere "-x0 N":  N è il valore in metri della posizione iniziale del grave sull'asse x
4) Scrivere "-y0 N":  N è il valore in metri della posizione iniziale del grave sull'asse y
5) Scrivere "-g N":  N è il valore in m/s^2 dell'accelerazione di gravità
6) Scrivere "-m N":  N è il valore in kg della massa del grave
7) Solo se si sta utilizzando lo studio 1,2,3,7 scrivere "-k N":  N è il valore del coefficiente di attrito viscoso
8) Solo se si sta utilizzando lo studio 1,2,3,5,6,7 (Per il 4 scrivere solo "-v0 K" con lo stesso significato della stessa scrittura in 8.2) ) scrivere "-modo_velocita N":  N è o 1 o 2 e ci indicano due opzioni di scrittura della velocità del grave

   8.1) Se N = 1 scrivere "-vx0 K -vy0 M":  K è il valore della componente della velocità iniziale del grave sull'asse x mentre M è il valore della componente della velocita iniziale del grave sull'asse y

   8.2) Se N = 2 scrivere "-v0 K -angolo M": K è il valore del modulo della velocità iniziale del grave mentre M è il valore dell'angolo in gradi (°) cui il grave viene lanciato rispetto al terreno
9) Solo se si sta utilizzando lo studio 4,5,6 scrivere "-k_min N -k_max M":  N indica il valore minimo del range di k per cui avviene lo studio mentre M il massimo valore dello stesso range
10) Solo se si sta utilizzando lo studio 7 scrivere "-casuale C" : C indica quale valore deve essere reso casuale tra x0, y0, g, m, k, v0, angolo, vx0, vy0
11) Solo se si sta utilizzando lo studio 7 scrivere "-n N -min M -max K": N indica il numero di casi che vengono studiati, M indica il valore minimo del range di valori generati casualmente e K indica il valore massimo dello stesso range

Tutto ciò che è stato indicato precedentemente deve essere scritto nella stessa riga lasciando uno spazio per ogni opzione e valore selezionato come mostra l'esempio dopo "usage:".

Esistono dei vincoli sui dati: 
1) g > 0
2) m > 0
3) y0 >= 0 , se y0 = 0 negli studi 1,2,3,5,6 vy0 > 0
4) k >= 0
5) nello studio 7: n>= 1 ; min <= max

IMPORTANTE PER L'OPZIONE 7:

Se la variabile casuale è x0, y0, g o m bisogna comunque assegnarle un valore fisso. Questo valore non influenzerà in alcun modo, purché fisicamente valido, la generazione casuale, anche se si trova al di fuori del range casuale.
Se la variabile invece è k, v0, angolo , vx0 o vy0 la si può omettere a meno che serva ad altri studi.

IMPORTANTE PER TUTTE LE OPZIONI:
Per passare da uno studio a quello successivo bisogna chiudere la finestra del grafico appena generato
