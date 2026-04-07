def sommeDiago1(M):
    somme = 0
    for i in range(len(M)):
        somme += M[i][i]
    return somme