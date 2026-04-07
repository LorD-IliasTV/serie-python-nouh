def verifMatriceCreuse(M):
    total = 0
    nuls = 0
    for ligne in M:
        for val in ligne:
            total += 1
            if val == 0:
                nuls += 1
    return nuls / total > 0.5