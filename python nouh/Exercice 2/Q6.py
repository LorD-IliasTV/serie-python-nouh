def repetition(M):
    n = len(M)
    vus = []
    for i in range(n):
        for j in range(n):
            val = M[i][j]
            if appartient(val, vus):
                return False
            vus.append(val)
    return True
