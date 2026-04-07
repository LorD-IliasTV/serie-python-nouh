def sommeCol(M, numC):
    somme = 0
    for i in range(len(M)):
        somme += M[i][numC]
    return somme