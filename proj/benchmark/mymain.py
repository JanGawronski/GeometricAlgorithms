import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backend_bases import MouseButton
from random import random, uniform
from math import sin, cos, pi
from time import time
from merge_hull import merge_hull_driver as merge_hull
from quickhull import quickhull
from monotone_chain import monotone_chain
from sys import setrecursionlimit
setrecursionlimit(10**6)



def generate_random_uniform_points(n=100, left=-100, right=100):
    return [(uniform(left, right), uniform(left, right)) for _ in range(n)]

def generate_random_points_on_circle(n, left=-5, right=5, center=None, radius=None):
    if center is None:
        center = ((left + right) / 2, (left + right) / 2)
    if radius is None:
        radius = (right - left) / 2

    points = []
    for _ in range(n):
        angle = random() * 2 * pi
        points.append((center[0] + cos(angle)*radius, center[1] + sin(angle)*radius))
    return points

def genetate_random_points_on_rectangle(n, left_upper_corner=(-10, 10), right_low_corner=(10, -10)):

    width = right_low_corner[0] - left_upper_corner[0]
    height = left_upper_corner[1] - right_low_corner[1]

    mul = 2 * (width + height)

    points = []
    
    for _ in range(n):
        point = random() * mul
        if point < width:
            points.append((left_upper_corner[0] + point, left_upper_corner[1]))
        elif point < width + height:
            points.append((right_low_corner[0], left_upper_corner[1] - point + width))
        elif point < 2 * width + height:
            points.append((right_low_corner[0] - point + width + height, right_low_corner[1]))
        else:
            points.append((left_upper_corner[0], right_low_corner[1] + point - 2 * width - height))
    
    return points

def genetate_random_points_on_square(n_axis, n_diagonal, left_lower_corner=(0, 0), right_upper_corner=(10, 10)):

    width = right_upper_corner[0] - left_lower_corner[0]

    points = []
    
    for _ in range(n_axis):
        points.append((0, left_lower_corner[1] + random() * width))
        points.append((left_lower_corner[0] + random() * width, 0))
    
    
    for _ in range(n_diagonal):
        x = random() * width
        points.append((left_lower_corner[0] + x, left_lower_corner[1] + x))        

        x = random() * width
        points.append((left_lower_corner[0] + x, left_lower_corner[1] - x + width))        


    points.append((left_lower_corner[0], left_lower_corner[1]))
    points.append((left_lower_corner[0], right_upper_corner[1]))
    points.append((right_upper_corner[0], left_lower_corner[1]))
    points.append((right_upper_corner[0], right_upper_corner[1]))

    return points

def benchmark():
    points_list = [(generate_random_uniform_points(10**4, -10**3, 10**3), "uniform", "10**4"),
                   (generate_random_uniform_points(10**5, -10**5, 10**3), "", "10**5"),
                   (generate_random_uniform_points(10**6, -10**3, 10**3), "", "10**6"),
              (generate_random_points_on_circle(10**2, radius=10**1, center=(0,0)), "circle", "10**2"),
              (generate_random_points_on_circle(10**3, radius=10**2, center=(0,0)), "", "10**3"),
              (generate_random_points_on_circle(10**4, radius=10**3, center=(0,0)), "", "10**4"),
              (genetate_random_points_on_rectangle(10**4, left_upper_corner=(-10**4, 10**4), right_low_corner=(10**4, -10**4)), "rectangle", "10**4"),
              (genetate_random_points_on_rectangle(10**4, left_upper_corner=(-10**4, 10**4), right_low_corner=(10**4, -10**4)), "", "10**5"),
              (genetate_random_points_on_rectangle(10**4, left_upper_corner=(-10**4, 10**4), right_low_corner=(10**4, -10**4)), "", "10**6"),
              (genetate_random_points_on_square(25 * 10**2, 20 * 10**2, right_upper_corner=(10**4, 10**4)), "square", "10**4"),
              (genetate_random_points_on_square(25 * 10**3, 20 * 10**3, right_upper_corner=(10**3, 10**3)), "", "10**5"),
              (genetate_random_points_on_square(25 * 10**4, 20 * 10**4, right_upper_corner=(10**3, 10**3)), "", "10**6")
              ]
    
    convex_hull_functions = [(quickhull, "quickhull"), (merge_hull, "merge_hull")]

    with open("benchmark.txt", "a+") as file:
        for convex_hull_function, convex_hull_function_name in convex_hull_functions:
            for points, name, points_len in points_list:
                if name != "":
                    file.write(f"{name}\n")
                file.write(f"\t{points_len}\n")
                start = time()
                convex_hull = convex_hull_function(points[:])
                end = time()
                print(f"{convex_hull_function_name} qualified {len(convex_hull)} points in {end - start} seconds")
                file.write(f"\t\t{convex_hull_function_name} qualified {len(convex_hull)} points in {end - start} seconds\n")




def main():
    benchmark()

if __name__ == "__main__":
   main()
