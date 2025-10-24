from collections import deque
import functools

def orient(a: tuple, b: tuple, c: tuple):
    return ((b[0] - a[0])*(c[1] - b[1]) - (b[1] - a[1])*(c[0] - b[0]))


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