def DureeTotaleNumeroAppele(numero, M):
    total = 0
    for appel in M:
        if appel[0] == numero and appel[2] == 1:
            total += appel[1]
    return total