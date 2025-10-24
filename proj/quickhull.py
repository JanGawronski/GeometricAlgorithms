from orientantion import is_clockwise, is_counter_clockwise

def line_point_distance(line: tuple[tuple[float, float], tuple[float, float]], point: tuple[float, float]) -> float:
    """Calculate the distance between a line and a point."""
    A = line[1][1] - line[0][1]
    B = line[0][0] - line[1][0]
    C = line[1][0] * line[0][1] - line[0][0] * line[1][1]
    
    return abs(A * point[0] + B * point[1] + C) / (A**2 + B**2)**.5

def find_hull(points: list[tuple[float, float]], left: tuple[float, float], right: tuple[float, float], steps) -> list[tuple[float, float]]:
    """Find the convex hull of a set of points."""
    if points == []:
        return []

    furthest = max(points, key=lambda x: line_point_distance((left, right), x))
    points.remove(furthest)

    left_index = steps[-1][1].index(left)
    steps.append(("o", steps[-1][1][:left_index + 1] + [furthest] + steps[-1][1][left_index + 1:]))

    left_points = [p for p in points if is_counter_clockwise(left, furthest, p)]
    right_points = [p for p in points if is_clockwise(right, furthest, p)]
    
    return find_hull(left_points, left, furthest, steps) + [furthest] + find_hull(right_points, furthest, right, steps)

def quickhull(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Calculate the convex hull of a set of points using the quickhull algorithm."""
    if len(points) <= 2:
        return points
    
    left = min(points)
    right = max(points)

    steps = [("o", [left, right, left])]

    points_above = [p for p in points if is_counter_clockwise(left, right, p)]
    points_below = [p for p in points if is_clockwise(left, right, p)]

    return steps, [left] + find_hull(points_above, left, right, steps) + [right] + find_hull(points_below, right, left, steps)


def main():
    from random import randint
    from jarvis import Jarvis
    points = [(randint(0, 1000), randint(0, 1000)) for _ in range(1000)]
    jarvis = sorted(Jarvis(points))
    hull = sorted(quickhull(points))
    try:
        assert jarvis == hull
    except:
        print(jarvis)
        print("is different from")
    finally:
        print(hull)

if __name__ == '__main__':
    main()