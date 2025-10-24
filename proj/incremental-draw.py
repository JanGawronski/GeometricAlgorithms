from visualizer.main import Visualizer
from random import uniform

def generate_uniform_points(left=-100, right=100, n=100):
    return [(uniform(left, right), uniform(left, right)) for _ in range(n)]

def incremental_algorithm_draw(Q):

    def draw_hull(vis: Visualizer, old, S):
        if old != None:
            vis.remove_figure(old)
        new = vis.add_line_segment([(S[i], S[(i+1)%len(S)]) for i in range(len(S))], color="orange")
        return new


    vis = Visualizer()
    vis.add_point(Q, s=5)
    if len(Q) < 3:
        return Q

    def orient(a, b, c):
        return ((b[0] - a[0])*(c[1] - b[1]) - (b[1] - a[1])*(c[0] - b[0]))

    # punkty posortowane po współrzędnej x
    points = sorted(Q, key= lambda x: x[0])

    # usuwanie puntków o tych samych współrzędnych x
    # (zostawia tylko 2 skrajne)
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
    SDraw = [vis.add_point(points[0], color="red", s=5)]
    if orient(points[0], points[1], points[2]) >= 0:
        S.append(points[1])
        SDraw.append(vis.add_point(points[1], color="red", s=5))
        S.append(points[2])
        SDraw.append(vis.add_point(points[2], color="red", s=5))
        r = 2
    else:
        S.append(points[2])
        SDraw.append(vis.add_point(points[2], color="red", s=5))
        S.append(points[1])
        SDraw.append(vis.add_point(points[1], color="red", s=5))
        r = 1
    # r - indeks skrajnie prawego punktu otoczki

    otc = draw_hull(vis, None, S)

    for i in range(3, len(points)):
        # znalezienie górnego punktu stycznego
        # i usunięcie tych, które znajdą się w środku otoczki
        j = r
        current = vis.add_point(points[i], s=5, color="orange")

        test1 = vis.add_line_segment((points[i], S[j]), color="green")
        while orient(points[i], S[j], S[(j+1)%len(S)]) <= 1e-6:
            j = (j+1)%len(S)
            
            vis.remove_figure(test1)

            test1 = vis.add_line_segment((points[i], S[j]), color="green")

        vis.remove_figure(test1)

        # znalezienie dolnego punktu stycznego
        # i usunięcie tych, które znajdą się w środku otoczki
        k = r

        test2 = vis.add_line_segment((points[i], S[k]), color="green")
        while orient(points[i], S[k], S[(k-1)%len(S)]) >= -1e-6:
            k = (k-1)%len(S)

            vis.remove_figure(test2)

            test2 = vis.add_line_segment((points[i], S[k]), color="green")

        vis.remove_figure(test2)

        # usunięcie wszystkich punktów między stycznymi
        if k <= j:
            for l in range(k+1, j):
                S.pop(k+1)
                vis.remove_figure(SDraw.pop(k+1))


            S.insert(j - (j-k-1), points[i])
            SDraw.insert(j - (j-k-1), vis.add_point(points[i], color="red", s=5))

            r = j - (j-k-1)
        else:   # indeks zerowy między k i j
            for l in range(len(S)-1, k, -1):
                S.pop()
                vis.remove_figure(SDraw.pop())

            for l in range(j-1, -1, -1):
                S.pop(0)
                vis.remove_figure(SDraw.pop(0))
            

            # w tym przypadku j zejdzie do zera, więc wstawiamy na początek
            S.insert(0, points[i])
            SDraw.insert(0, vis.add_point(points[i], color="red", s=5))

            r = 0

        otc = draw_hull(vis, otc, S)

        vis.remove_figure(current)


    return vis


if __name__ == '__main__':

    from random import shuffle
    points = generate_uniform_points()

    vis = incremental_algorithm_draw(points)

    vis.save_gif()

    