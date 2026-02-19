import subnet

3. 



while True:
    op= input("1. Per convertire cidr in dot\n2. Per convertire dot in cidr\n3. Calcolare la maschera Jolly\n4. Calcolare l'indirizzo di rete\n5. Per uscire\n\n")
    if op == "5":
        break


    elif op=="1":
        check = subnet.checkcidr()
        if check[0] == True:
            dot= subnet.cidrdot(check[1])
            print(dot)


    elif op =="2":
        
        check= subnet.checkdot()
        if check[0] == True:
            cidr= subnet.dotcidr(check[1])
            print(cidr)

    elif op =="3":
        pass
    elif op =="4":
        pass
        
        


        
