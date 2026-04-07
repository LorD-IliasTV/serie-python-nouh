def sommeDiago2(M):
    n = len(M)
    somme = 0
    for i in range(n):
        somme += M[i][n - 1 - i]
    return somme