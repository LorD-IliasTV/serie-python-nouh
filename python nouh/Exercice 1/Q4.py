def NumeroLePlusAppele(M):
    numeros = numerosAppeles(M)
    if not numeros:
        return None
    max_duree = -1
    meilleur_num = None
    for num in numeros:
        duree = DureeTotaleNumeroAppele(num, M)
        if duree > max_duree:
            max_duree = duree
            meilleur_num = num
    return meilleur_num