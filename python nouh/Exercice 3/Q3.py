def Convertir_Liste_To_Matrice(L, NbrDeLignes, NbrDeColonnes):
    M = []
    for i in range(NbrDeLignes):
        M.append([0] * NbrDeColonnes)
    for element in L:
        valeur = element[0]
        ligne  = element[1]
        col    = element[2]
        M[ligne][col] = valeur
    return M