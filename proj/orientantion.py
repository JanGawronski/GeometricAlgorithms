def det(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
    """Calculate the determinant of three points. Returns a positive value if the points are in counter-clockwise order, a negative value if the points are in clockwise order, and 0 if the points are collinear."""
    return a[0] * b[1] + a[1] * c[0] + b[0] * c[1] - b[1] * c[0] - a[0] * c[1] - a[1] * b[0]

def is_clockwise(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> bool:
    """Check if three points are in clockwise order."""
    return det(a, b, c) < -10**-10

def is_counter_clockwise(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> bool:
    """Check if three points are in counter-clockwise order."""
    return det(a, b, c) > 10**-10

def is_collinear(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> bool:
    """Check if three points are collinear."""
    return abs(det(a, b, c)) <= 10**-10