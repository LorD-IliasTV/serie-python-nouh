def numerosAppeles(M):
    liste = []
    for appel in M:
        num = appel[0]
        type_appel = appel[2]
        if type_appel == 1:
            if not appartient(num, liste):
                liste.append(num)
    return liste