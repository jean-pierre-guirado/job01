list_index = []
liste_arrondie = []
def arrondir_note(list_index):
    for i in range (len(list_index)) :
    
        if list_index[i]%5 != 0:
            list_index[i] += 3
            if list_index[i]%5 != 0:
                list_index[i] = list_index[i] -1
                if list_index[i]%5 != 0:
                    list_index[i] = list_index[i] -1
    return list_index                


num = int(input("entrée les nombre de note : "))
for i in range (num):
    note = int(input("entrée les notes : "))
    list_index.append(note)

liste_arrondie = arrondir_note(list_index)

print(liste_arrondie)
for note in liste_arrondie :


    if note >= 40 :
        print(note,"test reussi")
            
    else:
        
        print(note ,"echouée")
