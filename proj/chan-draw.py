from visualizer.main import Visualizer
from collections import deque
import functools
from random import uniform
from math import log2, ceil

def generate_uniform_points(left=-100, right=100, n=100):
    return [(uniform(left, right), uniform(left, right)) for _ in range(n)]

def graham_algorithm(Q):
    if len(Q) < 3:
        return Q

    def orient(a, b, c):
        return ((b[0] - a[0])*(c[1] - b[1]) - (b[1] - a[1])*(c[0] - b[0]))

    starting_point = 0
    for i in range(1, len(Q)):
        if Q[i][1] < Q[starting_point][1]:
            starting_point = i
        elif Q[i][1] == Q[starting_point][1] and Q[i][0] < Q[starting_point][0]:
            starting_point = i

    points = [Q[i] for i in range(len(Q)) if i != starting_point]
    assert(len(points) == len(Q) - 1)

    def cmp(a, b):
        return orient(Q[starting_point], b, a)

    points.sort(key=functools.cmp_to_key(cmp))
    
    # usuwanie punktów współliniowych, zostawianie najbardziej oległego od początkowego
    for i in range(1, len(points)):
        if abs(orient(Q[starting_point], points[i-1], points[i])) < 1e-6:
            if (points[i-1][0] - Q[starting_point][0])**2 + (points[i-1][1] - Q[starting_point][1])**2 > \
            (points[i][0] - Q[starting_point][0])**2 + (points[i][1] - Q[starting_point][1])**2:
                points[i] = None
                points[i], points[i-1] = points[i-1], points[i]
            else:
                points[i-1] = None


    # ready_points - zbiór punktów przygotowany do wykonania algorytmu
    ready_points = [None] * (len(points) + 1)
    ready_points[0] = Q[starting_point]
    ready_points[1:] = [points[i] for i in range(len(points)) if points[i] != None]

    if len(ready_points) < 3:
        return ready_points

    S = deque()
    S.append(ready_points[0])
    S.append(ready_points[1])
    S.append(ready_points[2])

    for i in range(3, len(ready_points)):
        while orient(S[-2], S[-1], ready_points[i]) <= 0:
            S.pop()
        S.append(ready_points[i])

    return list(S)


def orient(a: tuple, b: tuple, c: tuple):
    return ((b[0] - a[0])*(c[1] - b[1]) - (b[1] - a[1])*(c[0] - b[0]))


def find_next_tangent(Q, p, last):
    # Q - otoczka, do której szukamy prawej stycznej z p
    # last - ostatni punkt, który był styczny
    i = last
    # na wypadek, jeśli p jest w Q, chyba nie powinno się zdarzyć
    if p == Q[i]:
        return (i+1)%len(Q)


    while orient(p, Q[i], Q[(i+1)%len(Q)]) <= 1e-5:
        if abs(orient(p, Q[i], Q[(i+1)%len(Q)])) < 1e-5:
            if (p[0]-Q[i][0])**2 + (p[1]-Q[i][1])**2 >\
            (p[0]-Q[(i+1)%len(Q)][0])**2 + (p[1]-Q[(i+1)%len(Q)][1])**2:
                return i

        i = (i+1)%len(Q)
        # na wypadek, jeśli p jest w Q, chyba nie powinno się zdarzyć
        if p == Q[i]:
            return (i+1)%len(Q)
    
    return i

def find_initial_tangent(Q, p):
    # na wypadek jeśli p jest w Q
    if p == Q[0]:
        return 1
    
    qi = 0
    for i in range(1, len(Q)):
        # na wypadek jeśli p jest w Q
        if p == Q[i]:
            return (i+1)%len(Q)
        
        if abs(orient(p, Q[qi], Q[i])) < 1e-5:
            if (p[0]-Q[i][0])**2 + (p[1]-Q[i][1])**2 >\
            (p[0]-Q[qi][0])**2 + (p[1]-Q[qi][1])**2:
                qi = i
        elif orient(p, Q[qi], Q[i]) < 0:
            qi = i

    return qi

def chans_algorithm_draw(Q):

    def orient(a: tuple, b: tuple, c: tuple):
        return ((b[0] - a[0])*(c[1] - b[1]) - (b[1] - a[1])*(c[0] - b[0]))

    p1 = Q[0]
    for i in range(1, len(Q)):
        if Q[i][1] < p1[1]:
            p1 = Q[i]
        elif Q[i][1] == p1[1] and Q[i][0] < p1[0]:
            p1 = Q[i]

    for t in range(1, ceil(log2(log2(len(Q)))+1)):
        m = 2 ** (2 ** t)

        vis = Visualizer()
        vis.add_point(Q, s=5)
        vis.add_point(p1, color="red", s=5)
        # p0 - dowolny punkt po lewej od p (nie istnieje, potrzebny tylko przy pierwszej iteracji)
        S = [(p1[0] - 10 ** 2, p1[1]), p1]

        k = ceil(len(Q) / m)

        # podział punktów na podzbiory rozmiaru około m
        Z = []
        last = 0
        for i in range(1, k+1):
            Z.append(Q[last:ceil(i * len(Q) / k)])
            last = ceil(i * len(Q) / k)

        # C[i] - otoczka podbioru Z[i]
        k = len(Z)
        C = [None for _ in range(k)]
        for i in range(k):
            C[i] = graham_algorithm(Z[i])
            vis.add_line_segment([(C[i][x], C[i][(x+1)%len(C[i])]) for x in range(len(C[i]))], color="blue")

        # lastK - indeks otoczki, z której jest punkt
        # lastKID - indeks tego punktu w otoczce

        for i in range(len(C)):
            for j in range(len(C[i])):
                if C[i][j] == p1:
                    lastK = i
                    lastKID = j
        
        last_tan = [None for _ in range(len(C))]
        # indeksy ostatniego rozważanego punktu na każdej z testowych otoczek
        for i in range(len(C)):
            if i != lastK:
                last_tan[i] = find_initial_tangent(C[i], p1)
            else:
                last_tan[i] = lastKID

        for i in range(m):
            if 0 == lastK:
                pi = (lastKID + 1)%len(C[lastK])
                last_tan[0] = pi
                p = C[0][pi]
            else:
                pi = find_next_tangent(C[0], S[i+1], last_tan[0])
                last_tan[0] = pi
                p = C[0][pi]

            ckangle = vis.add_line_segment((S[i+1], C[0][pi]), color="green")
            vis.remove_figure(ckangle)

            laskKUpdate = 0
            for j in range(1, k):
                if j == lastK:
                    qi = (lastKID + 1)%len(C[lastK])
                    last_tan[j] = qi
                else:
                    qi = find_next_tangent(C[j], S[i+1], last_tan[j])
                    last_tan[j] = qi

                ckangle = vis.add_line_segment((S[i+1], C[j][qi]), color="green")

                if orient(S[i+1], C[j][qi], p) > 0:
                # jeśli q jest mniej na lewo od odcinka S[i+1] p
                # (czyli odcinek S[i+1] q będzie tworzył większy kąt z S[i] S[i+1])
                    p = C[j][qi]
                    pi = qi
                    laskKUpdate = j

                elif orient(S[i+1], C[j][qi], p) == 0:
                # jeśli S[i+1] q i p są współliniowe, to bierzemy najdalszy
                    if (S[i+1][0] - C[j][qi][0]) ** 2 + (S[i+1][1] - C[j][qi][1]) ** 2 >\
                    (S[i+1][0] - p[0]) ** 2 + (S[i+1][1] - p[1]) ** 2:
                        p = C[j][qi]
                        pi = qi
                        laskKUpdate = j
                
                vis.remove_figure(ckangle)

            # end
            lastKID = pi
            lastK = laskKUpdate
            assert(C[lastK][pi] == p)
            
            if p == S[1]:
                vis.add_line_segment((S[1], S[-1]), color="orange")
                return vis
            else:
                S.append(p)
                vis.add_point(p, color="red", s=5)
                vis.add_line_segment((S[-2], S[-1]), color="orange")
        
        # jeżeli wcześniej pętla się nie zakończyła, to znaczy że m < h, gdzie h to liczba punktów w otoczce
        # Przechodzimy do kolejnej iteracji algorytmu, z odpowiednio większą wartością m



if __name__ == '__main__':
    from random import shuffle
    points = generate_uniform_points()
    shuffle(points)
    vis = chans_algorithm_draw(points)

    vis.save_gif()
