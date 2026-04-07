def Convertir_Matrice_To_Liste(M):
    L = []
    for i in range(len(M)):
        for j in range(len(M[i])):
            if M[i][j] != 0:
                L.append([M[i][j], i, j])
    return L