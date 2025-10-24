import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backend_bases import MouseButton


def draw_points(points, categories, steps, filename = "plot"):
    fig, ax = plt.subplots()
    plt.axis('off')
    ax.axis('equal')
    ax.set(xlim=(-1, 1), ylim=(-1, 1))
    ax.spines['top'].set_color('none')
    ax.spines['bottom'].set_position('zero')
    ax.spines['left'].set_position('zero')
    ax.spines['right'].set_color('none')

    plt.plot([x for x, y in points] + [points[0][0]], [y for x, y in points] + [points[0][1]], linewidth=.5, color="black")

    plt.plot([points[i][0] for i in categories[0]], [points[i][1] for i in categories[0]], ".", color = "#00cc00", ms=15, markeredgecolor='none')
    plt.plot([points[i][0] for i in categories[1]], [points[i][1] for i in categories[1]], ".", color = "#ff0000", ms=15, markeredgecolor='none')
    plt.plot([points[i][0] for i in categories[2]], [points[i][1] for i in categories[2]], ".", color = "#333399", ms=15, markeredgecolor='none')
    plt.plot([points[i][0] for i in categories[3]], [points[i][1] for i in categories[3]], ".", color = "#bbe0e3", ms=15, markeredgecolor='none')
    plt.plot([points[i][0] for i in categories[4]], [points[i][1] for i in categories[4]], ".", color = "#663300", ms=15, markeredgecolor='none')

    plt.savefig(filename + ".png", dpi=500, bbox_inches='tight', pad_inches=0)

    if steps == []:
        return

    data = [([], []) for _ in range(len(steps) + 1)]
    lines = [ax.plot([], [], color="red")[0] for _ in range(len(steps) + 1)]

    steps.insert(0, (0, 0))

    steps = [(i, steps[i]) for i in range(len(steps))]



    def update(frame):
        i, frame = frame
        data[i] = ([points[frame[0]][0], points[frame[1]][0]], [points[frame[0]][1], points[frame[1]][1]])

        for line, d in zip(lines, data):
            line.set_data(*d)

        return *lines,

    ani = FuncAnimation(fig, update, frames=steps, blit=True)
    
    ani.save(filename=filename + ".gif", writer="ffmpeg", fps=1, dpi=500)

    
def get_points_by_clicking():
    fig, ax = plt.subplots()
    line, = ax.plot([], [], linewidth=.5, color="black", animated=True)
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


def det(a, b, c):
    return a[0] * b[1] + a[1] * c[0] + b[0] * c[1] - b[1] * c[0] - a[0] * c[1] - a[1] * b[0]


def categorize_points(points):
    categories = [[], [], [], [], []]
    for i in range(len(points)):
        if points[(i - 1) % len(points)][1] < points[i][1] and points[(i + 1) % len(points)][1] < points[i][1]:
            detererminant = det(points[(i - 1) % len(points)], points[i], points[(i + 1) % len(points)])
            if detererminant > 0:
                categories[0].append(i)
            else:
                categories[3].append(i)
        elif points[(i - 1) % len(points)][1] > points[i][1] and points[(i + 1) % len(points)][1] > points[i][1]:
            detererminant = det(points[(i - 1) % len(points)], points[i], points[(i + 1) % len(points)])
            if detererminant > 0:
                categories[1].append(i)
            else:
                categories[2].append(i)
        else:
            categories[4].append(i)

    return categories

def triangulate(points, categories):
    starting_point = categories[0][0]
    ending_point = categories[1][0]    

    sequence = [(starting_point, 2)]

    l = starting_point
    r = starting_point

    while l != ending_point and r != ending_point:
        if points[(l + 1) % len(points)][1] > points[(r - 1) % len(points)][1]:
            sequence.append(((l + 1) % len(points), 0))
            l = (l + 1) % len(points)
        else:
            sequence.append(((r - 1) % len(points), 1))
            r = (r - 1) % len(points)


    sequence[-1] = (ending_point, 2)

    stack = [sequence[0], sequence[1]]

    steps = []

    for i in range(2, len(sequence)):
        if sequence[i][1] != stack[-1][1]:
            for j in range(len(stack)):
                if abs(sequence[i][0] - stack[j][0]) != 1 and abs(sequence[i][0] - stack[j][0]) != len(points) - 1:
                    steps.append((sequence[i][0], stack[j][0]))
            stack = [stack[-1], sequence[i]]
        else:
            while len(stack) > 1 and (det(points[sequence[i][0]], points[stack[-1][0]], points[stack[-2][0]]) < 0 and sequence[i][1] == 0 or det(points[sequence[i][0]], points[stack[-1][0]], points[stack[-2][0]]) > 0 and sequence[i][1] == 1):
                steps.append((sequence[i][0], stack[-2][0]))
                stack.pop()
            stack.append(sequence[i])

    return steps


def main():
    get_points_from_user = True
    save_points_to_file = True
    get_points_from_file = False

    points = []
    if get_points_from_user:
        points = get_points_by_clicking()
    
    if save_points_to_file:
        with open("input/points.txt", "w+") as f:
            f.write(str(points))

    if get_points_from_file:
        with open("input/points.txt", "r") as f:
            points = eval(f.read())


    categories = categorize_points(points)

    steps = []

    if len(categories[2]) == 0 and len(categories[3]) == 0:
        steps = triangulate(points, categories)
    else:
        print("Polygon is not monotone")

    draw_points(points, categories, steps)


if __name__ == "__main__":
    main()