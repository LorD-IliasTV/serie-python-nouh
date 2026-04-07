def numerosManques(M):
    liste = []
    for appel in M:
        num = appel[0]
        type_appel = appel[2]
        if type_appel == 0 and not num.startswith('08'):
            if not appartient(num, liste):
                liste.append(num)
    return liste