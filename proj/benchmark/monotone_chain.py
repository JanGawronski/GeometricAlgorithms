def det(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
    """Calculate the determinant of three points. Returns a positive value if the points are in counter-clockwise order, a negative value if the points are in clockwise order, and 0 if the points are collinear."""
    return a[0] * b[1] + a[1] * c[0] + b[0] * c[1] - b[1] * c[0] - a[0] * c[1] - a[1] * b[0]

def is_clockwise(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> bool:
    """Check if three points are in clockwise order."""
    return det(a, b, c) < -10**-10


def monotone_chain(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Calculate the convex hull of a set of points using the monotone chain algorithm."""
    points = sorted(set(points))
    lower = []
    for p in points:
        while len(lower) >= 2 and not is_clockwise(lower[-2], lower[-1], p):
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and not is_clockwise(upper[-2], upper[-1], p):
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]
