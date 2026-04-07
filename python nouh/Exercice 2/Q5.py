def appartenance(M):
    n = len(M)
    for i in range(n):
        for j in range(n):
            if not (1 <= M[i][j] <= n * n):
                return False
    return True