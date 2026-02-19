#Creare delle funzioni che mi permettono di convertire una subnet mask dot decimal
#in cidr e viceversa

#255.255.255.0 /24

#/24 255.255.255.0


def checkcidr():
    stato= False
    while stato == False:
        try:
        
            cidr= int(input("Inserisci cidr da convertire in dot: "))
            while cidr <2 or cidr >32:
                cidr= int(input("Inserisci cidr da convertire in dot: "))
            return True,cidr
            
        except ValueError:
            stato=False
            print("Inserisci solo l'intero")


def checkdot():
    dot = input("Inserisci dot da convertire in cidr: ")
    stato = False

    while stato == False:
        punti = dot.count(".")

        if punti == 3:
            dot = dot.split(".")

            try:
                lista = []
                for e in dot:
                    val = int(e)

                    # controllo range
                    if val < 0 or val > 255:
                        print("Valori fuori range 0-255...")
                        stato = False
                        break

                    lista.append(val)

                # Se abbiamo 4 numeri validi
                if len(lista) == 4:

                    # valori ammessi per subnet mask
                    validi = [255,254,252,248,240,224,192,128,0]

                    for v in lista:
                        if v not in validi:
                            print("Non è una subnet mask valida...")
                            stato = False
                            break
                    else:
                        # controllo monotonia (no grande-piccolo-grande)
                        trovato_minore = False

                        for i in range(1, 4):
                            if lista[i] > lista[i-1]:
                                print("Subnet non valida (ordine errato)...")
                                stato = False
                                break

                            if lista[i] < 255:
                                trovato_minore = True

                            if trovato_minore and lista[i] == 255:
                                print("Subnet non valida (255 dopo uno zero)...")
                                stato = False
                                break
                        else:
                            stato = True

                if stato:
                    return stato, lista
                else:
                    dot = input("Inserisci dot da convertire in cidr: ")

            except:
                print("Usa il formato corretto....")
                dot = input("Inserisci dot da convertire in cidr: ")
        else:
            print("Usa il formato corretto...")
            dot = input("Inserisci dot da convertire in cidr: ")
        


def dotcidr(dot):
    #dot= ["255","255","255","0"]
    for i in range(4):
        dot[i] = format(int(dot[i]),"b")
    #dot= ["111111111","11111111","11111111","00000000"]
    dot= "".join(dot)
    cidr= dot.count("1")
    return cidr

def cidrdot(cidr):
    #cidr=24
    dot=[]
    for i in range(32):
        if i < cidr:
            dot.append("1")
        else:
            dot.append("0")
    ottetto1=int("".join(dot[0:8]),2)
    ottetto2=int("".join(dot[8:16]),2)
    ottetto3=int("".join(dot[16:24]),2)
    ottetto4=int("".join(dot[24:32]),2)
    dot= str(ottetto1) + "." + str(ottetto2) + "." + str(ottetto3) + "." + str(ottetto4)
    return dot




    
