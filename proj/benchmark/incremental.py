def incremental_algorithm(Q):
    if len(Q) < 3:
        return Q

    def orient(a, b, c):
        return ((b[0] - a[0])*(c[1] - b[1]) - (b[1] - a[1])*(c[0] - b[0]))

    # punkty posortowane po współrzędnej x
    points = sorted(Q, key= lambda x: x[0])

    i = 0
    while i < len(points):
        beg = i
        i += 1
        lastx = points[beg][0]
        while i < len(points) and points[i][0] == lastx:
            i += 1
        if i - beg > 2:
            ymax = ymin = beg
            for j in range(beg + 1, i):
                if points[j][1] > points[ymax][1]:
                    ymax = j
                elif points[j][1] < points[ymin][1]:
                    ymin = j
            for j in range(beg, i):
                if j != ymax and j != ymin:
                    points[j] = None
        
    points = [points[i] for i in range(len(points)) if points[i] != None]


    # 3 początkowe punkty
    # otoczka przeciwnie do ruchu wskazówek zegara
    S = [points[0]]
    if orient(points[0], points[1], points[2]) > 0:
        S.append(points[1])
        S.append(points[2])
        r = 2
    else:
        S.append(points[2])
        S.append(points[1])
        r = 1
    
    # r - indeks skrajnie prawego punktu otoczki

    for i in range(3, len(points)):
        # znalezienie górnego punktu stycznego
        # i usunięcie tych, które znajdą się w środku otoczki
        j = r

        while orient(points[i], S[j], S[(j+1)%len(S)]) <= 0:
            j = (j+1)%len(S)

        # znalezienie dolnego punktu stycznego
        # i usunięcie tych, które znajdą się w środku otoczki
        k = r

        while orient(points[i], S[k], S[(k-1)%len(S)]) >= 0:
            k = (k-1)%len(S)

        # usunięcie wszystkich punktów między stycznymi
        if k <= j:
            for l in range(k+1, j):
                S.pop(k+1)
            
            S.insert(j - (j-k-1), points[i])
            r = j - (j-k-1)
        else:   # indeks zerowy między k i j
            for l in range(len(S)-1, k, -1):
                S.pop()
            
            for l in range(j-1, -1, -1):
                S.pop(0)

            # w tym przypadku j zejdzie do zera, więc wstawiamy na początek
            S.insert(0, points[i])
            r = 0

            
    return S



    