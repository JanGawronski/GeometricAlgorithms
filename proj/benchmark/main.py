from random import uniform, randint, random
from math import sin, cos, pi
from time import time
from chan import chans_algorithm, graham_algorithm
from jarvis import Jarvis as jarvis_algorithm
from incremental import incremental_algorithm
from quickhull import quickhull
from merge_hull import merge_hull_driver
from monotone_chain import monotone_chain
from sys import setrecursionlimit

def generate_uniform_points(left=-100, right=100, n=100):
    return [(uniform(left, right), uniform(left, right)) for _ in range(n)]

def generate_circle_points(O, R, n=100):
    points = [None]*n
    for i in range(n):
        t = uniform(0, 2*pi)
        points[i] = (R*cos(t) + O[0], R*sin(t) + O[1])

    return points

def generate_rectangle_points(a=(-10, -10), b=(10, -10), c=(10, 10), d=(-10, 10), n=100):
    points = [None]*n
    top_right = (max(a[0], b[0], c[0], d[0]), max(a[1], b[1], c[1], d[1]))
    bottom_left = (min(a[0], b[0], c[0], d[0]), min(a[1], b[1], c[1], d[1]))
    for i in range(n):
        where = randint(0, 3)
        if where == 0:      #top
            points[i] = (uniform(bottom_left[0], top_right[0]), top_right[1])
        elif where == 1:    #bottom
            points[i] = (uniform(bottom_left[0], top_right[0]), bottom_left[1])
        elif where == 2:    #right
            points[i] = (top_right[0], uniform(bottom_left[1], top_right[1]))
        else:               #left
            points[i] = (bottom_left[0], uniform(bottom_left[1], top_right[1]))
    return points

def generate_square_points(a=(0, 0), b=(10, 0), c=(10, 10), d=(0, 10),
                           axis_n=25, diag_n=20):
    points = [None]*(axis_n + diag_n + 4)
    points[0] = a
    points[1] = b
    points[2] = c
    points[3] = d
    # wiadomo że kwadrat ma jeden wierzchołek w punkcie (0, 0)
    bottom_left = (0, 0)
    side = max(a[0], b[0], c[0])    # potrzeba sprawdzić conajmniej 3,
    # żeby mieć pewność że patrzymy na jakiś po prawej
    top_right = (side, side)

    for i in range(4, axis_n + 4):
        choose_axis = randint(0, 1)
        if choose_axis == 0: #OX
            points[i] = (0, uniform(0, side))
        else:
            points[i] = (uniform(0, side), 0)

    for i in range(4 + axis_n, diag_n + axis_n + 4):
        choose_diag = randint(0, 1)
        if choose_diag == 0:    #(0, 0) -> (side, side)
            temp = uniform(0, side)
            points[i] = (temp, temp)
        else:   #(0, side) -> (side, 0)
            temp = uniform(0, side)
            points[i] = (temp, side - temp)
    
    return points


if __name__ == '__main__':
    setrecursionlimit(10**6)

    # ============================ TESTY ====================================
    points_a_timetest = [generate_uniform_points(-1000, 1000, 10**3), generate_uniform_points(-1000, 1000, 10**4),
                        generate_uniform_points(-1000, 1000, 10**5), generate_uniform_points(-1000, 1000, 10**6)]

    points_b_timetest = [generate_circle_points((0, 0), 1000, 100), generate_circle_points((0, 0), 1000, 1000),
                        generate_circle_points((0, 0), 1000, 5000), generate_circle_points((0, 0), 1000, 10000)]

    points_c_timetest = [generate_rectangle_points((0, 0), (1000, 0), (1000, 2000), (0, 2000), 10**3),
                        generate_rectangle_points((0, 0), (1000, 0), (1000, 2000), (0, 2000), 10**4),
                        generate_rectangle_points((0, 0), (1000, 0), (1000, 2000), (0, 2000), 10**5),
                        generate_rectangle_points((0, 0), (1000, 0), (1000, 2000), (0, 2000), 10**6),
                        generate_rectangle_points((0, 0), (1000, 0), (1000, 2000), (0, 2000), 10**7)]

    points_d_timetest = [generate_square_points((0, 0), (10**3, 0), (10**3, 10**3), (0, 10**3), 10**3, 10**3),
                        generate_square_points((0, 0), (10**3, 0), (10**3, 10**3), (0, 10**3), 10**4, 10**4),
                        generate_square_points((0, 0), (10**3, 0), (10**3, 10**3), (0, 10**3), 10**5, 10**5),
                        generate_square_points((0, 0), (10**3, 0), (10**3, 10**3), (0, 10**3), 10**6, 10**6),
                        generate_square_points((0, 0), (10**3, 0), (10**3, 10**3), (0, 10**3), 10**7, 10**7)]


    which_tests = (True, True, True, True)

    if which_tests[0]:
        print("========Points A========")
        for i in range(len(points_a_timetest)):
            start = time()
            res_graham = graham_algorithm(points_a_timetest[i])
            graham = time()
            res_jarvis = jarvis_algorithm(points_a_timetest[i])
            jarvis = time()
            res_chan = chans_algorithm(points_a_timetest[i])
            chan = time()
            res_inc = incremental_algorithm(points_a_timetest[i])
            incremental = time()
            res_quick = quickhull(points_a_timetest[i])
            quick = time()
            res_merge = merge_hull_driver(points_a_timetest[i])
            merge = time()
            res_monotone = monotone_chain(points_a_timetest[i])
            monotone = time()
            print("Liczba punktów:", len(points_d_timetest[i]))
            print("Punkty w otoczce:", len(res_graham))
            print("Graham:", round(graham - start, 4), "s")
            print("Jarvis:", round(jarvis - graham, 4), "s")
            print("Chan:", round(chan - jarvis, 4), "s")
            print("Incremental:", round(incremental - chan, 4), "s")
            print("Quickhull:", round(quick - incremental, 4), "s")
            print("Mergehull:", round(merge - quick, 4), "s")
            print("Monotone chain:", round(monotone - merge, 4), "s")
            print()

    if which_tests[1]:
        print("========Points B========")
        for i in range(len(points_b_timetest)):
            start = time()
            res_graham = graham_algorithm(points_b_timetest[i])
            graham = time()
            res_jarvis = jarvis_algorithm(points_b_timetest[i])
            jarvis = time()
            res_chan = chans_algorithm(points_b_timetest[i])
            chan = time()
            res_inc = incremental_algorithm(points_b_timetest[i])
            incremental = time()
            res_quick = quickhull(points_b_timetest[i])
            quick = time()
            res_merge = merge_hull_driver(points_b_timetest[i])
            merge = time()
            res_monotone = monotone_chain(points_b_timetest[i])
            monotone = time()

            print("Liczba punktów:", len(points_d_timetest[i]))
            print("Punkty w otoczce:", len(res_graham))
            print("Graham:", round(graham - start, 4), "s")
            print("Jarvis:", round(jarvis - graham, 4), "s")
            print("Chan:", round(chan - jarvis, 4), "s")
            print("Incremental:", round(incremental - chan, 4), "s")
            print("Quickhull:", round(quick - incremental, 4), "s")
            print("Mergehull:", round(merge - quick, 4), "s")
            print("Monotone chain:", round(monotone - merge, 4), "s")
            print()

    if which_tests[2]:
        print("========Points C========")
        for i in range(len(points_c_timetest)):
            start = time()
            res_graham = graham_algorithm(points_c_timetest[i])
            graham = time()
            res_jarvis = jarvis_algorithm(points_c_timetest[i])
            jarvis = time()
            res_chan = chans_algorithm(points_c_timetest[i])
            chan = time()
            res_inc = incremental_algorithm(points_c_timetest[i])
            incremental = time()
            res_quick = quickhull(points_c_timetest[i])
            quick = time()
            res_merge = merge_hull_driver(points_c_timetest[i])
            merge = time()
            res_monotone = monotone_chain(points_c_timetest[i])
            monotone = time()
            
            print("Liczba punktów:", len(points_d_timetest[i]))
            print("Punkty w otoczce:", len(res_graham))
            print("Graham:", round(graham - start, 4), "s")
            print("Jarvis:", round(jarvis - graham, 4), "s")
            print("Chan:", round(chan - jarvis, 4), "s")
            print("Incremental:", round(incremental - chan, 4), "s")
            print("Quickhull:", round(quick - incremental, 4), "s")
            print("Mergehull:", round(merge - quick, 4), "s")
            print("Monotone chain:", round(monotone - merge, 4), "s")
            print()

    if which_tests[3]:
        print("========Points D========")
        for i in range(len(points_d_timetest)): 
            start = time()
            res_graham = graham_algorithm(points_d_timetest[i])
            graham = time()
            res_jarvis = jarvis_algorithm(points_d_timetest[i])
            jarvis = time()
            res_chan = chans_algorithm(points_d_timetest[i])
            chan = time()
            res_inc = incremental_algorithm(points_d_timetest[i])
            incremental = time()
            res_quick = quickhull(points_d_timetest[i])
            quick = time()
            res_merge = merge_hull_driver(points_d_timetest[i])
            merge = time()
            res_monotone = monotone_chain(points_d_timetest[i])
            monotone = time()
            
            print("Liczba punktów:", len(points_d_timetest[i]))
            print("Punkty w otoczce:", len(res_graham))
            print("Graham:", round(graham - start, 4), "s")
            print("Jarvis:", round(jarvis - graham, 4), "s")
            print("Chan:", round(chan - jarvis, 4), "s")
            print("Incremental:", round(incremental - chan, 4), "s")
            print("Quickhull:", round(quick - incremental, 4), "s")
            print("Mergehull:", round(merge - quick, 4), "s")
            print("Monotone chain:", round(monotone - merge, 4), "s")
            print()

