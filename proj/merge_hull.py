from orientantion import is_clockwise, is_counter_clockwise, is_collinear

def merge(left: list[tuple[float, float]], right: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Merge two convex hulls."""

    if left == []:
        return right
    
    if right == []:
        return left


    # Find upper tangent
    left_upper = max(range(len(left)), key=lambda i: left[i])
    right_upper = min(range(len(right)), key=lambda i: right[i])

    while True:
        if is_counter_clockwise(left[left_upper], right[right_upper], right[(right_upper - 1) % len(right)]):
            right_upper = (right_upper - 1) % len(right)
        elif is_clockwise(right[right_upper], left[left_upper], left[(left_upper + 1) % len(left)]):
            left_upper = (left_upper + 1) % len(left)
        else:
            break
    
    # Find lower tangent
    left_lower = max(range(len(left)), key=lambda i: left[i])
    right_lower = min(range(len(right)), key=lambda i: right[i])

    while True:
        if is_clockwise(left[left_lower], right[right_lower], right[(right_lower + 1) % len(right)]):
            right_lower = (right_lower + 1) % len(right)
        elif is_counter_clockwise(right[right_lower], left[left_lower], left[(left_lower - 1) % len(left)]):
            left_lower = (left_lower - 1) % len(left)
        else:
            break
    
    # Build the merged hull
    merged_hull = []
    i = left_upper
    while True:
        merged_hull.append(left[i])
        if i == left_lower:
            break
        i = (i + 1) % len(left)
    
    i = right_lower
    while True:
        merged_hull.append(right[i])
        if i == right_upper:
            break
        i = (i + 1) % len(right)
    
    merged_hull_without_collinear = []

    for i in range(len(merged_hull)):
        if not is_collinear(merged_hull[(i - 1) % len(merged_hull)], merged_hull[i], merged_hull[(i + 1) % len(merged_hull)]):
            merged_hull_without_collinear.append(merged_hull[i])
    
    return merged_hull_without_collinear


def merge_hull(points: list[tuple[float, float]], steps) -> list[tuple[float, float]]:
    """Calculate the convex hull of a set of points using the merge hull algorithm."""
    if len(points) <= 2:
        return points
    
    if len(points) == 3:
        if is_clockwise(points[0], points[1], points[2]):
            points[1], points[2] = points[2], points[1]
        return points

    left = merge_hull(points[:len(points) // 2], steps)
    if left != []:
        steps.append(("m", left + [left[0]]))
    else:
        steps.append(("m", left))

    right = merge_hull(points[len(points) // 2:], steps)
    if right != []:
        steps.append(("m", right + [right[0]]))
    else:
        steps.append(("m", right))

    steps.append("mr")

    return merge(left, right)

def merge_hull_driver(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Driver function for merge_hull."""
    if len(points) <= 3:
        return points, points

    points = sorted(set(points))
    temp = [points[0]]
    for i in range(1, len(points) - 1):
        if not (points[i - 1][0] == points[i][0] == points[i + 1][0]):
            temp.append(points[i])
        
    points = temp + [points[-1]]

    steps = []
    convex_hull = merge_hull(points, steps)

    steps.append(("m", convex_hull + [convex_hull[0]]))

    return steps, convex_hull


def main():
    from random import random
    from jarvis import Jarvis
    points = [(random(), random()) for _ in range(1000)]
    jarvis = sorted(Jarvis(points))
    hull = sorted(merge_hull(points))
    try:
        assert jarvis == hull
    except:
        print(jarvis)
        print("is different from")
    finally:
        print(hull)

if __name__ == '__main__':
    main()