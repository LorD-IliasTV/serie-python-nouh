def magique(M):
    if not appartenance(M) or not repetition(M):
        return False
    n = len(M)
    ref = sommeLigne(M, 0)
    for i in range(1, n):
        if sommeLigne(M, i) != ref:
            return False
    for j in range(n):
        if sommeCol(M, j) != ref:
            return False
    if sommeDiago1(M) != ref or sommeDiago2(M) != ref:
        return False
    return True