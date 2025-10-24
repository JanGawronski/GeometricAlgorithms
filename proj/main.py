import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backend_bases import MouseButton
from random import random, uniform
from math import sin, cos, pi
from time import time
from graham import Graham
from jarvis import Jarvis
from merge_hull import merge_hull_driver as merge_hull
from quickhull import quickhull
from monotone_chain import monotone_chain
from sys import setrecursionlimit
setrecursionlimit(10**6)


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


    x_convex_hulls_data, y_convex_hulls_data = [], []
    convex_hulls = [ax.plot([], [], color="C1")[0] for _ in range(1000)]
    to_pop = False

    def update(frame):
        nonlocal xdata, ydata
        nonlocal xdatacheck, ydatacheck
        nonlocal x_convex_hulls_data, y_convex_hulls_data
        nonlocal to_pop
        xdatacheck = []
        ydatacheck = []    
    
        if frame[0] == "c":
            xdatacheck = [xdata[-1], frame[1][0]]
            ydatacheck = [ydata[-1], frame[1][1]]
        elif frame[0] == "o":
            xdata = [x for x, y in frame[1]]
            ydata = [y for x, y in frame[1]]
        elif frame == "mr":
            to_pop = True
        elif frame[0] == "m":
            if to_pop:            
                x_convex_hulls_data.pop()
                y_convex_hulls_data.pop()
                x_convex_hulls_data.pop()
                y_convex_hulls_data.pop()
                to_pop = False
            x_convex_hulls_data.append([x for x, y in frame[1]])
            y_convex_hulls_data.append([y for x, y in frame[1]])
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
        for i in range(len(x_convex_hulls_data)):
            convex_hulls[i].set_data([x_convex_hulls_data[i], y_convex_hulls_data[i]])
        for i in range(len(x_convex_hulls_data), len(convex_hulls)):
            convex_hulls[i].set_data([], [])

        return *lines, convex_points, *convex_hulls,

    ani = FuncAnimation(fig, update, frames=steps, blit=True)
    
    ani.save(filename=filename, writer="ffmpeg", fps=2, dpi=500)

def get_points_by_clicking():
    fig, ax = plt.subplots()
    line, = ax.plot([], [], ".", color="black", animated=True)
    x, y = [], []

    ax.set(xlim=(-1, 1), ylim=(-1, 1))
    plt.axis('off')
    ax.spines['top'].set_color('none')
    ax.spines['bottom'].set_position('zero')
    ax.spines['left'].set_position('zero')
    ax.spines['right'].set_color('none')
    plt.tight_layout()


    def on_click(event):
        if event.inaxes and event.button is MouseButton.LEFT:
            x.append(event.xdata)
            y.append(event.ydata)
            line.set_data(x, y)
            ax.draw_artist(line)


    fig.canvas.draw() 
    def update(): 
        line.set_data(x, y)
        fig.canvas.blit(ax.bbox) 

    timer = fig.canvas.new_timer(interval = 1) 
    timer.add_callback(update) 
    timer.start() 
    
    binding_id = plt.connect('button_press_event', on_click)

    plt.show()
    
    return [(float(x), float(y)) for x, y in zip(x, y)]

    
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
              (genetate_random_points_on_rectangle(10**5, left_upper_corner=(-10**4, 10**4), right_low_corner=(10**4, -10**4)), "", "10**5"),
              (genetate_random_points_on_rectangle(10**6, left_upper_corner=(-10**4, 10**4), right_low_corner=(10**4, -10**4)), "", "10**6"),
              (genetate_random_points_on_square(25 * 10**2, 20 * 10**2, right_upper_corner=(10**4, 10**4)), "square", "10**4"),
              (genetate_random_points_on_square(25 * 10**3, 20 * 10**3, right_upper_corner=(10**3, 10**3)), "", "10**5"),
              (genetate_random_points_on_square(25 * 10**4, 20 * 10**4, right_upper_corner=(10**3, 10**3)), "", "10**6")
              ]
    
    convex_hull_functions = [(quickhull, "QuickHull"), (monotone_chain, "MonotoneChain"), (Jarvis, "Jarvis"), (Graham, "Graham")]

    with open("benchmark.txt", "a+") as file:
        for convex_hull_function, convex_hull_function_name in convex_hull_functions:
            for points, name, points_len in points_list:
                if name != "":
                    file.write(f"{name}\n")
                file.write(f"\t{points_len}\n")
                start = time()
                _, convex_hull = convex_hull_function(points)
                end = time()
                print(f"{convex_hull_function_name} qualified {len(convex_hull)} points in {end - start} seconds")
                file.write(f"\t\t{convex_hull_function_name} qualified {len(convex_hull)} points in {end - start} seconds\n")




def main():
    generate_animations = False
    test_performance_on_large_sets = False

    if test_performance_on_large_sets:
        benchmark()


    points_list = [#(generate_random_uniform_points(1000000), "uniform"),
                   #(genetate_random_points_on_rectangle(1000000), "rectangle"),
                   #(generate_random_points_on_circle(100000), "circle"),
                   (genetate_random_points_on_square(250000, 200000), "square")]


    convex_hull_functions = [(merge_hull, "MergeHull"), (quickhull, "QuickHull")]

    with open("data.txt", "w+") as file:
        for convex_hull_function, convex_hull_function_name in convex_hull_functions:
            file.write(f"{convex_hull_function_name}\n")
            for points, name in points_list:
                file.write(f"\t{name}\n")
                file.write(f"\t\tPoints: {points}\n")
                file.write(f"\t\tLength of points: {len(points)}\n")
                start = time()
                steps, convex_hull = convex_hull_function(points[:])
                runtime = time() - start
                file.write(f"\t\tConvex hull: {convex_hull}\n")
                file.write(f"\t\tLength of convex hull: {len(convex_hull)}\n")
                file.write(f"\t\tTime: {runtime}\n")
                if generate_animations:
                    draw_points(points, steps, f"{convex_hull_function_name}_{name}.gif")



if __name__ == "__main__":
   #main()
   points = get_points_by_clicking()
   steps, convex_hull = quickhull(points)
   draw_points(points, steps, "test.gif")