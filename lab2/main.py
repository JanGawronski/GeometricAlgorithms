import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from random import random
from math import sin, cos, pi
from functools import cmp_to_key
from time import time


def draw_points(points, steps, filename = "plot", autoscale = False):
    fig, ax = plt.subplots()
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    
    if autoscale:
        ax.autoscale()
    else:
        ax.axis('equal')
    
    xpoints = []
    ypoints = []
    for x, y in points:
        xpoints.append(x)
        ypoints.append(y)

    plt.plot(xpoints, ypoints, ".", ms = 5, markeredgecolor='none')

    xdata, ydata = [], []
    xdatacheck, ydatacheck = [], []
    lines = [ax.plot([], [],)[0], ax.plot([], [], )[0]]
    convex_points = ax.plot([], [], ".r", ms=5, markeredgecolor='none')[0]



    def update(frame):
        xdatacheck = []
        ydatacheck = []    
    
        if frame[0] == "c":
            xdatacheck = [xdata[-1], frame[1][0]]
            ydatacheck = [ydata[-1], frame[1][1]]
        else:
            if frame == "r":
                xdata.pop()
                ydata.pop()
            else:
                xdata.append(frame[0])
                ydata.append(frame[1])

        lines[0].set_data([xdata, ydata])
        lines[1].set_data([xdatacheck, ydatacheck])
        convex_points.set_data([xdata, ydata])


        return *lines, convex_points,

    ani = FuncAnimation(fig, update, frames=steps, blit=True)
    
    ani.save(filename=filename, writer="ffmpeg", fps=5, dpi=500)

    
def generate_random_uniform_points(n, left=-100, right=100):
    mul = right - left
    points = []
    for _ in range(n):
        points.append((random() * mul + left, random() * mul + left))

    return points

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



def det(a, b, c):
    return a[0] * b[1] + a[1] * c[0] + b[0] * c[1] - b[1] * c[0] - a[0] * c[1] - a[1] * b[0]

def Graham(points):

    epsilon = 10**-12

    min_y = min(points, key=lambda x: x[1])[1]

    min_y_points = []
    for point in points:
        if point[1] == min_y:
            min_y_points.append(point)
    
    min_x = min(min_y_points, key=lambda x: x[0])[0]


    temp_points = []

    for point in points:
        if point == (min_x, min_y):
            continue
        temp_points.append(point)

    points = temp_points

    def cmp(point1, point2):
        nonlocal epsilon
        nonlocal min_x
        nonlocal min_y

        if (min_x, min_y) == point1 or point1 == point2 or (min_x, min_y) == point2:
            return 0

        determinant = det((min_x, min_y), point1, point2)
        product_of_lengths_of_vectors = ((min_x - point1[0])**2 + (min_y - point1[1])**2)**.5 * ((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)**.5
        
        if determinant / abs(product_of_lengths_of_vectors) < -epsilon:
            return 1
        
        if determinant / abs(product_of_lengths_of_vectors) > epsilon:
            return -1
        
        return 0
    
    sorted_points = sorted(points, key = cmp_to_key(cmp))

    points.append((min_x, min_y))


    temp_points = [sorted_points[0]]

    for i in range(1, len(sorted_points)):
        determinant = det((min_x, min_y), temp_points[-1], sorted_points[i])
        productOfVectorsLength = ((min_x - temp_points[-1][0]) ** 2 + (min_y - temp_points[-1][1])**2)**.5 * ((temp_points[-1][0] - sorted_points[i][0]) ** 2 + (temp_points[-1][1] - sorted_points[i][1]) ** 2)**.5
        
        if abs(determinant / productOfVectorsLength) < epsilon:
            if (min_x - temp_points[-1][0])**2 + (min_y - temp_points[-1][1])**2 < (min_x - sorted_points[i][0])**2 + (min_y - sorted_points[i][1])**2:
                temp_points[-1] = sorted_points[i]

        else:
            temp_points.append(sorted_points[i])
    
    sorted_points = temp_points


    steps = [(min_x, min_y), sorted_points[0]]
    stack = [(min_x, min_y), sorted_points[0]]


    for x, y in sorted_points[1:]:
        stack.append((x, y))
        steps.append(("c", (x, y)))

        determinant = det(stack[-3], stack[-2], stack[-1])
        productOfVectorsLength = ((stack[-3][0] - stack[-2][0]) ** 2 + (stack[-3][1] - stack[-2][1])**2)**.5 * ((stack[-2][0] - stack[-1][0]) ** 2 + (stack[-2][1] - stack[-1][1]) ** 2)**.5
            
        while determinant / abs(productOfVectorsLength) < epsilon:
            stack.pop()
            stack.pop()
            steps.append("r")
            stack.append((x, y))
            steps.append(("c", (x, y)))

            determinant = det(stack[-3], stack[-2], stack[-1])
            productOfVectorsLength = ((stack[-3][0] - stack[-2][0]) ** 2 + (stack[-3][1] - stack[-2][1])**2)**.5 * ((stack[-2][0] -stack[-1][0]) ** 2 + (stack[-2][1] - stack[-1][1]) ** 2)**.5
            
        
        steps.append((x,y))

    steps.append((min_x, min_y))

    return steps, stack


def Jarvis(points):

    epsilon = 10**-12

    min_y = min(points, key=lambda x: x[1])[1]

    min_y_points = []
    for point in points:
        if point[1] == min_y:
            min_y_points.append(point)
    
    min_x = min(min_y_points, key=lambda x: x[0])[0]

    convex_hull = [(min_x, min_y)]
    steps = [(min_x, min_y)]
    

    min_angle = 2
    convex_hull.append((0,0))
    
    for x, y in points:
        if x == min_x and y == min_y:
            continue
 
        determinant = det((x, y), (min_x, min_y), (min_x + 1, min_y))
        angle = 0

        if y != min_y:
            angle = determinant / ((x-min_x)**2 + (y-min_y)**2)**.5
        
        if x < min_x:
            angle = 2 - angle
        
        if angle < min_angle or abs(angle - min_angle) < epsilon and (x-min_x)**2 + (y-min_y)**2 > (convex_hull[-1][0]-min_x)**2 + (convex_hull[-1][1]-min_y)**2:
            min_angle = angle
            convex_hull[-1] = (x, y)
            steps.append(("c", (x, y)))

    steps.append(convex_hull[-1])


    while convex_hull[-1] != convex_hull[0]:
        rightmost_point = (min_x, min_y)
        for point in points:
            if point == rightmost_point or point == convex_hull[-1]:
                continue

            determinant = det(convex_hull[-1], rightmost_point, point)
            productOfVectorsLength = ((convex_hull[-1][0] - rightmost_point[0]) ** 2 + (convex_hull[-1][1] - rightmost_point[1])**2)**.5 * ((rightmost_point[0] - point[0]) ** 2 + (rightmost_point[1] - point[1]) ** 2)**.5
            
            if determinant / abs(productOfVectorsLength) < -epsilon or abs(determinant / productOfVectorsLength) < epsilon and ((point[0] - convex_hull[-1][0])**2 + (point[1] - convex_hull[-1][1])**2) > (convex_hull[-1][0] - rightmost_point[0])**2 + (convex_hull[-1][1] - rightmost_point[1])**2:
                rightmost_point = point
                steps.append(("c", point))  
                          
        convex_hull.append(rightmost_point)
        steps.append(rightmost_point)
    
    return steps, convex_hull[:-1]

def benchmark():
    points_list = [(generate_random_uniform_points(10**4, -10**4, 10**4), "uniform", "10**4"),
                   (generate_random_uniform_points(10**5, -10**5, 10**5), "", "10**5"),
                   (generate_random_uniform_points(10**6, -10**6, 10**6), "", "10**6"),
              (generate_random_points_on_circle(10**2, radius=10**1, center=(0,0)), "circle", "10**2"),
              (generate_random_points_on_circle(10**3, radius=10**2, center=(0,0)), "", "10**3"),
              (generate_random_points_on_circle(10**4, radius=10**3, center=(0,0)), "", "10**4"),
              (genetate_random_points_on_rectangle(10**4, left_upper_corner=(-10**4, 10**4), right_low_corner=(10**4, -10**4)), "rectangle", "10**4"),
              (genetate_random_points_on_rectangle(10**5, left_upper_corner=(-10**5, 10**5), right_low_corner=(10**5, -10**5)), "", "10**5"),
              (genetate_random_points_on_rectangle(10**6, left_upper_corner=(-10**6, 10**6), right_low_corner=(10**6, -10**6)), "", "10**6"),
              (genetate_random_points_on_square(25 * 10**2, 20 * 10**2, right_upper_corner=(10**4, 10**4)), "square", "10**4"),
              (genetate_random_points_on_square(25 * 10**3, 20 * 10**3, right_upper_corner=(10**5, 10**5)), "", "10**5"),
              (genetate_random_points_on_square(25 * 10**4, 20 * 10**4, right_upper_corner=(10**6, 10**6)), "", "10**6")
              ]
    
    with open("benchmark.txt", "w+") as file:
        for points, name, points_len in points_list:
            if name != "":
                file.write(f"{name}\n")
            file.write(f"\t{points_len}\n")

            start = time()
            _, convex_hull = Graham(points)
            end = time()
            file.write(f"\t\tGraham qualified {len(convex_hull)} points in {end - start} seconds\n")

            start = time()
            _, convex_hull = Jarvis(points)
            end = time()
            file.write(f"\t\tJarvis qualified {len(convex_hull)} points in {end - start} seconds\n")



def main():
    generate_animations = True
    test_performance_on_large_sets = False

    if test_performance_on_large_sets:
        benchmark()


    points_list = [(generate_random_uniform_points(100), "uniform"),
                   (genetate_random_points_on_rectangle(50), "rectangle"),
                   (generate_random_points_on_circle(100), "circle"),
                   (genetate_random_points_on_square(25, 20), "square")]


    with open("data.txt", "w+") as file:

        file.write("Graham\n")

        for points, name in points_list:
            file.write(f"\t{name}\n")
            file.write(f"\t\tPoints: {points}\n")
            file.write(f"\t\tLength of points: {len(points)}\n")
            start = time()
            steps, convex_hull = Graham(points)
            runtime = time() - start
            file.write(f"\t\tConvex hull: {convex_hull}\n")
            file.write(f"\t\tLength of convex hull: {len(convex_hull)}\n")
            file.write(f"\t\tTime: {runtime}\n")
            if generate_animations:
                draw_points(points, steps, f"Graham_{name}.gif")


        file.write("Jarvis\n")

        for points, name in points_list:
            file.write(f"\t{name}\n")
            file.write(f"\t\tPoints: {points}\n")
            file.write(f"\t\tLength of points: {len(points)}\n")
            start = time()
            steps, convex_hull = Jarvis(points)
            runtime = time() - start
            file.write(f"\t\tConvex hull: {convex_hull}\n")
            file.write(f"\t\tLength of convex hull: {len(convex_hull)}\n")
            file.write(f"\t\tTime: {runtime}\n")
            if generate_animations:
                draw_points(points, steps, f"Jarvis_{name}.gif")



if __name__ == "__main__":
    main()