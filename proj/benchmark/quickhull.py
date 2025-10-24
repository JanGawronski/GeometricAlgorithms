def det(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
    """Calculate the determinant of three points. Returns a positive value if the points are in counter-clockwise order, a negative value if the points are in clockwise order, and 0 if the points are collinear."""
    return a[0] * b[1] + a[1] * c[0] + b[0] * c[1] - b[1] * c[0] - a[0] * c[1] - a[1] * b[0]

def is_clockwise(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> bool:
    """Check if three points are in clockwise order."""
    return det(a, b, c) < -10**-10

def is_counter_clockwise(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> bool:
    """Check if three points are in counter-clockwise order."""
    return det(a, b, c) > 10**-10

def line_point_distance(line: tuple[tuple[float, float], tuple[float, float]], point: tuple[float, float]) -> float:
    """Calculate the distance between a line and a point."""
    A = line[1][1] - line[0][1]
    B = line[0][0] - line[1][0]
    C = line[1][0] * line[0][1] - line[0][0] * line[1][1]
    
    return abs(A * point[0] + B * point[1] + C) / (A**2 + B**2)**.5

def find_hull(points: list[tuple[float, float]], left: tuple[float, float], right: tuple[float, float]) -> list[tuple[float, float]]:
    """Find the convex hull of a set of points."""
    if points == []:
        return []
    
    furthest = max(points, key=lambda x: line_point_distance((left, right), x))
    points.remove(furthest)

    left_points = [p for p in points if is_counter_clockwise(left, furthest, p)]
    right_points = [p for p in points if is_clockwise(right, furthest, p)]

    del points
    
    return find_hull(left_points, left, furthest) + [furthest] + find_hull(right_points, furthest, right)

def quickhull(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Calculate the convex hull of a set of points using the quickhull algorithm."""
    if len(points) <= 2:
        return points
    
    left = min(points)
    right = max(points)

    points_above = [p for p in points if is_counter_clockwise(left, right, p)]
    points_below = [p for p in points if is_clockwise(left, right, p)]

    return [left] + find_hull(points_above, left, right) + [right] + find_hull(points_below, right, left)