import matplotlib.pyplot as plt
from random import random
from math import sin, cos, pi
from numpy.linalg import det
from numpy import float32
import os

def draw_points(abovePoints, onPoints, underPoints, a, b, filename = "plot", autoscale = False):
    fig, ax = plt.subplots()
    ax.set_xlabel('x')  
    ax.set_ylabel('y')
    
    minx = min([*abovePoints, *onPoints, *underPoints], key=lambda x:x[0])[0]
    miny = min([*abovePoints, *onPoints, *underPoints], key=lambda x:x[1])[1]
    maxx = max([*abovePoints, *onPoints, *underPoints], key=lambda x:x[0])[0]
    maxy = max([*abovePoints, *onPoints, *underPoints], key=lambda x:x[1])[1]

    if autoscale:
        ax.autoscale()
    else:
        ax.axis('equal')
    
    xpoints = []
    ypoints = []
    for x, y in abovePoints:
        xpoints.append(x)
        ypoints.append(y)
    plt.plot(xpoints, ypoints, ".b", ms = 2, markeredgecolor='none')

    xpoints = []
    ypoints = []
    for x, y in underPoints:
        xpoints.append(x)
        ypoints.append(y)
    plt.plot(xpoints, ypoints, ".g", ms = 2, markeredgecolor='none')

    slope = (b[1] - a[1]) / (b[0] - a[0])
    intercept = a[1] - slope * a[0]
    
    plt.plot([minx, maxx], [slope * minx + intercept, slope * maxx + intercept], "r", linewidth=.7)

    xpoints = []
    ypoints = []
    for x, y in onPoints:
        xpoints.append(x)
        ypoints.append(y)
    plt.plot(xpoints, ypoints, ".y", ms = 2, markeredgecolor='none')
    
    if not os.path.exists("plots"):
        os.mkdir("plots")

    plt.savefig(os.path.join("plots", filename), dpi=1000)

def generate_random_uniform_points(n, left=-1000, right=1000):
    mul = right - left
    points = []
    for _ in range(n):
        points.append((random() * mul + left, random() * mul + left))

    return points

def generate_random_points_on_circle(n, left=-100, right=100, center=None, radius=None):
    if center is None:
        center = ((left + right) / 2, (left + right) / 2)
    if radius is None:
        radius = (right - left) / 2
    points = []
    for _ in range(n):
        angle = random() * 2 * pi
        points.append((center[0] + cos(angle)*radius, center[1] + sin(angle)*radius))
    return points

def generate_random_points_on_line(n, a=(-1, 0), b=(1, .1), left=-1000, right=1000):
    slope = (b[1] - a[1]) / (b[0] - a[0])
    intercept = a[1] - slope * a[0]
    mul = right - left
    points = []
    for _ in range(n):
        x = random() * mul + left
        points.append((x, slope * x + intercept))
    
    return points

def calculate_2x2_determinant(a, b, c):
    return (a[0] - c[0]) * (b[1] - c[1]) - (a[1] - c[1]) * (b[0] - c[0])

def calculate_3x3_determinant(a, b, c):
    return a[0] * b[1] + a[1] * c[0] + b[0] * c[1] - b[1] * c[0] - a[0] * c[1] - a[1] * b[0]

def calculate_2x2_determinant_lib(a, b, c):
    return det([[a[0] - c[0], a[1] - c[1]], [b[0] - c[0], b[1] - c[1]]])

def calculate_3x3_determinant_lib(a, b, c):
    return det([[*a, 1], [*b, 1], [*c, 1]])


def categorize_points(points, calculate_determinant, a, b, precision):
    a = (-1, 0)
    b = (1, .1)

    abovePoints = []
    onPoints = []
    underPoints = []

    for x, y in points:
        det = calculate_determinant(a, b, (x, y))
        if det > precision:
            abovePoints.append((x, y))
        elif det < -precision:
            underPoints.append((x, y))
        else:
            onPoints.append((x, y))
    
    return abovePoints, onPoints, underPoints


def main():
    drawing = False # makes 40 plots

    a = (-1, 0)
    b = (1, .1)
    

    methods_of_calculating_determinant = [calculate_2x2_determinant, calculate_2x2_determinant_lib, 
                                          calculate_3x3_determinant, calculate_3x3_determinant_lib]
    
    precision = [0, 10**-14, 10**-12, 10**-10, 10**-8]

    with open("data.txt", "w+") as file:
        file.write("2x2\t2x2_lib\t3x3\t3x3_lib\n")

    #10**5 losowych punktów z przedziału [-1000, 1000]
    points_uniform_1000 = [generate_random_uniform_points(10**5, -1000, 1000)]
    points_uniform_1000.append([(float32(x), float32(y)) for x, y in points_uniform_1000[0]])


    with open("data.txt", "a+") as file:
        file.write("Uniform 1000\n")

    for points in points_uniform_1000:
        with open("data.txt", "a+") as file:
            file.write(f"\t{str(type(points[0][0]))}\n")
        
        for prec in precision:
            cat_points = []
            with open("data.txt", "a+") as file:
                file.write(f"\t\t{prec}\n")
        
            for det in methods_of_calculating_determinant:
                cat_points.append(categorize_points(points, det, a, b, prec))
                if drawing:
                    draw_points(cat_points[-1][0], cat_points[-1][1], cat_points[-1][2], a, b, f"Uniform_1000_{"float32" if type(points[0][0]) == float32 else "float64"}_{prec}_{(str(det)).split(" ")[1]}")
                with open("data.txt", "a+") as file:
                    file.write(f"\t\t\t{str(len(cat_points[-1][0])).ljust(10)} {str(len(cat_points[-1][1])).ljust(10)} {str(len(cat_points[-1][2])).ljust(10)}\n")

    #10**5 losowych punktów z przedziału [-10**14, 10**14]
    with open("data.txt", "a+") as file:
        file.write("Uniform 1e14\n")
    points_uniform_1e14 = [generate_random_uniform_points(10**5, -10**14, 10**14)]
    points_uniform_1e14.append([(float32(x), float32(y)) for x, y in points_uniform_1e14[0]])


    for points in points_uniform_1e14:
        with open("data.txt", "a+") as file:
            file.write(f"\t{str(type(points[0][0]))}\n")
        
        for prec in precision:
            cat_points = []
            with open("data.txt", "a+") as file:
                file.write(f"\t\t{prec}\n")
        
            for det in methods_of_calculating_determinant:
                cat_points.append(categorize_points(points, det, a, b, prec))
                if drawing:
                    draw_points(cat_points[-1][0], cat_points[-1][1], cat_points[-1][2], a, b, f"Uniform_1e-14_{"float32" if type(points[0][0]) == float32 else "float64"}_{prec}_{(str(det)).split(" ")[1]}")
                with open("data.txt", "a+") as file:
                    file.write(f"\t\t\t{str(len(cat_points[-1][0])).ljust(10)} {str(len(cat_points[-1][1])).ljust(10)} {str(len(cat_points[-1][2])).ljust(10)}\n")

    # 1000 losowych punktów o na okręgu
    with open("data.txt", "a+") as file:
        file.write("Circle\n")

    points_circle = [generate_random_points_on_circle(10**3, center=(0,0), radius=100)]
    points_circle.append([(float32(x), float32(y)) for x, y in points_circle[0]])

    for points in points_circle:
        with open("data.txt", "a+") as file:
            file.write(f"\t{str(type(points[0][0]))}\n")
        
        for prec in precision:
            cat_points = []
            with open("data.txt", "a+") as file:
                file.write(f"\t\t{prec}\n")
        
            for det in methods_of_calculating_determinant:
                cat_points.append(categorize_points(points, det, a, b, prec))
                if drawing:
                    draw_points(cat_points[-1][0], cat_points[-1][1], cat_points[-1][2], a, b, f"Circle_{"float32" if type(points[0][0]) == float32 else "float64"}_{prec}_{(str(det)).split(" ")[1]}")
                with open("data.txt", "a+") as file:
                    file.write(f"\t\t\t{str(len(cat_points[-1][0])).ljust(10)} {str(len(cat_points[-1][1])).ljust(10)} {str(len(cat_points[-1][2])).ljust(10)}\n")
    

    
    # 1000 losowych punktów na prostej
    with open("data.txt", "a+") as file:
        file.write("Line\n")

    points_line = [generate_random_points_on_line(10**3, a, b, -1000, 1000)]
    points_line.append([(float32(x), float32(y)) for x, y in points_line[0]])

    for points in points_line:
        with open("data.txt", "a+") as file:
            file.write(f"\t{str(type(points[0][0]))}\n")
        
        for prec in precision:
            cat_points = []
            with open("data.txt", "a+") as file:
                file.write(f"\t\t{prec}\n")
        
            for det in methods_of_calculating_determinant:
                cat_points.append(categorize_points(points, det, a, b, prec))
                if drawing:
                    draw_points(cat_points[-1][0], cat_points[-1][1], cat_points[-1][2], a, b, f"Line_{"float32" if type(points[0][0]) == float32 else "float64"}_{prec}_{(str(det)).split(" ")[1]}")
                with open("data.txt", "a+") as file:
                    file.write(f"\t\t\t{str(len(cat_points[-1][0])).ljust(10)} {str(len(cat_points[-1][1])).ljust(10)} {str(len(cat_points[-1][2])).ljust(10)}\n")


if __name__ == "__main__":
    main()