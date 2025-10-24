import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backend_bases import MouseButton
from sortedcontainers import SortedSet
from time import time


def draw_points(lines, steps, filename = "plot"):
    fig, ax = plt.subplots()
    plt.axis('off')
    ax.axis('equal')
    ax.set(xlim=(-1, 1), ylim=(-1, 1))
    ax.spines['top'].set_color('none')
    ax.spines['bottom'].set_position('zero')
    ax.spines['left'].set_position('zero')
    ax.spines['right'].set_color('none')

    for line in lines:
        plt.plot([x for (x, y) in line], [y for (x, y) in line], linewidth=.5, color="black")

    plt.plot([point[0] for line in lines for point in line], [point[1] for line in lines for point in line], ".b", ms=5, markeredgecolor='none')

    plt.savefig(filename + ".png", dpi=500, bbox_inches='tight', pad_inches=0)

    if steps == []:
        return

    xdata, ydata = [], []
    xdatacheck, ydatacheck = [], []
    xpoints, ypoints = [], []
    xmarker, ymarker = [], []

    
    future_intersections = ax.plot([], [], ".y", ms=5, markeredgecolor='none')[0]
    intersections = ax.plot([], [], ".r", ms=5, markeredgecolor='none')[0]
    ends = ax.plot([], [], ".g", ms=5, markeredgecolor='none')[0]
    marker = ax.plot([], [], linewidth=1, color="red")[0]

    text = ax.text(0.5, 1.05, '', transform=ax.transAxes, ha='center')
    counter = 0

    def update(frame):
        nonlocal xmarker, ymarker, counter
        if frame[0] != "a":
            xmarker = [frame[1][0], frame[1][0]]
            ymarker = [-1, 1]

        if frame[0] == "i":
            xdata.append(frame[1][0])
            ydata.append(frame[1][1])
        elif frame[0] in ("s", "e"):
            xpoints.append(frame[1][0])
            ypoints.append(frame[1][1])
        elif frame[0] == "a":
            xdatacheck.append(frame[1][0])
            ydatacheck.append(frame[1][1])

        intersections.set_data([xdata, ydata])
        future_intersections.set_data([xdatacheck, ydatacheck])
        ends.set_data([xpoints, ypoints])
        marker.set_data([xmarker, ymarker])

        counter += 1
        text.set_text(f'Frame {counter}: {frame}')

        return intersections, future_intersections, ends, marker,


    ani = FuncAnimation(fig, update, frames=steps, blit=True)
    
    ani.save(filename=filename + ".gif", writer="ffmpeg", fps=1, dpi=500)

    
def get_points_by_clicking():
    fig, ax = plt.subplots()
    lines = [ax.plot([], [], linewidth=.5, color="black", animated=True)[0] for _ in range(100)]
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
            if len(x) > 0 and len(x[-1]) == 1:
                x[-1].append(event.xdata)
                y[-1].append(event.ydata)
            else:
                x.append([event.xdata])
                y.append([event.ydata])
            
            for i in range(len(x)):
                lines[i].set_data(x[i], y[i])
                ax.draw_artist(lines[i])


    fig.canvas.draw() 
    def update(): 
        for i in range(len(x)):
            lines[i].set_data(x[i], y[i])
            ax.draw_artist(lines[i])
        fig.canvas.blit(ax.bbox) 

    timer = fig.canvas.new_timer(interval = 1) 
    timer.add_callback(update) 
    timer.start() 
    
    binding_id = plt.connect('button_press_event', on_click)

    plt.show()
    
    return [((float(x[0]), float(y[0])), (float(x[1]), float(y[1]))) if x[0] < x[1] else ((float(x[1]), float(y[1])), (float(x[0]), float(y[0]))) for x, y in zip(x, y) if len(x) > 1]

def intersection_place(line1, line2):
    ((x1, y1), (x2, y2)), ((x3, y3), (x4, y4))  = (line1, line2) if line1[0][0] < line2[0][0] else (line2, line1)


    denominator = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if denominator == 0:
        return None

    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / denominator

    if not 0 <= t <= 1:
        return None

    x = x1 + t * (x2 - x1)
    y = y1 + t * (y2 - y1)
    return x, y

def get_all_intersections(lines):
    events = SortedSet([(point, event, index) for index, line in enumerate(lines) for event, point in enumerate(line)], key=lambda x: x[0][0])
    state = SortedSet(key=lambda x: x[0])

    line_to_state = [None for _ in range(len(lines))]

    steps = []

    while events:
        point, event, line_index = events.pop(0)
        if event == 0:
            steps.append(("s", point))
            point_index = state.bisect((point[1], line_index))
            state.add((point[1], line_index))
            line_to_state[line_index] = point[1]
            if point_index > 0 and (intersection := intersection_place(lines[line_index], lines[state[point_index - 1][1]])) is not None and intersection[0] > point[0]:
                events.add((intersection, 2, (state[point_index - 1][1], line_index)))
                steps.append(("a", intersection))
            if point_index < len(state) - 1 and (intersection := intersection_place(lines[line_index], lines[state[point_index + 1][1]])) is not None and intersection[0] > point[0]:
                events.add((intersection, 2 , (line_index, state[point_index + 1][1])))
                steps.append(("a", intersection))

        elif event == 1:
            steps.append(("e", point))
            point_index = state.bisect((point[1], "_")) - 1
            if point_index > 0 and point_index < len(state) - 1 and (intersection := intersection_place(lines[state[point_index - 1][1]], lines[state[point_index + 1][1]])) is not None and intersection[0] > point[0]:
                events.add((intersection, 2, (state[point_index - 1][1], state[point_index + 1][1])))
                steps.append(("a", intersection))
            state.pop(point_index)
            line_to_state[line_index] = None

        elif event == 2:
            steps.append(("i", point))
            point_index = state.bisect((line_to_state[line_index[0]], "_")) - 1
            point1, val1 = state.pop(point_index)
            point2, val2 = state.pop(point_index)
            state.add((point1, val2))
            state.add((point2, val1))
            line_to_state[line_index[0]], line_to_state[line_index[1]] = line_to_state[line_index[1]], line_to_state[line_index[0]]
            if point_index > 0 and (intersection := intersection_place(lines[state[point_index - 1][1]], lines[state[point_index][1]])) is not None and intersection[0] > point[0]:
                events.add((intersection, 2, (state[point_index - 1][1], state[point_index][1])))
                steps.append(("a", intersection))
            if point_index < len(state) - 2 and (intersection := intersection_place(lines[state[point_index + 1][1]], lines[state[point_index + 2][1]])) is not None and intersection[0] > point[0]:
                events.add((intersection, 2, (state[point_index + 1][1], state[point_index + 2][1])))
                steps.append(("a", intersection))
    
    return steps
    

            
def main():
    lines = get_points_by_clicking()

    start = time()
    steps = [("i", intersection) for i in range(len(lines)) for j in range(i + 1, len(lines)) if (intersection := intersection_place(lines[i], lines[j])) is not None]
    print(f"Found {len([command for command, point in steps if command[0] == "i"])} intersections in {time() - start} seconds")

    steps = get_all_intersections(lines)
    
    start = time()
    print(f"Found {len([command for command, point in steps if command[0] == "i"])} intersections in {time() - start} seconds")

    draw_points(lines, steps, "plot")

if __name__ == "__main__":
    main()