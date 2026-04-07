def listeNoire(M):
    LNoir = []
    for appel in M:
        heure = appel[3]
        type_appel = appel[2]
        num = appel[0]
        if type_appel == -1 and '00h00' <= heure <= '08h00':
            if not appartient(num, LNoir):
                LNoir.append(num)
    return LNoir