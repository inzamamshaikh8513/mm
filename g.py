def romtoint(ri):
    rom = {'M': 1000,'D': 500,'C':100,'L': 50,'X': 10,'V': 5,'I':1}
    RES = 0

    for i in range(0,len(ri) - 1):
     if rom[ri[i] < rom[ri[i+1]]]:
        RES -= rom[ri[i]]
     else:
           RES += rom[ri[i]]
    return RES + rom[ri[-1]] 

rom = input("type a roman number: ")   
print("integer form: ", romtoint(rom))   

