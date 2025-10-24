from orientantion import is_clockwise

def monotone_chain(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Calculate the convex hull of a set of points using the monotone chain algorithm."""
    points.sort()
    steps = [points[0]]
    lower = [points[0]]
    for p in points[1:]:
        steps.append(("c", p))
        while len(lower) >= 2 and not is_clockwise(lower[-2], lower[-1], p):
            lower.pop()
            steps.append("r")
            steps.append(("c", p))
        lower.append(p)
        steps.append(p)
    upper = []
    for p in reversed(points):
        steps.append(("c", p))
        while len(upper) >= 2 and not is_clockwise(upper[-2], upper[-1], p):
            upper.pop()
            steps.append("r")
            steps.append(("c", p))
        upper.append(p)
        steps.append(p)
    return steps, lower[:-1] + upper[:-1]

def main():
    from random import randint
    from jarvis import Jarvis
    points = [(randint(0, 1000), randint(0, 1000)) for _ in range(1000)]
    jarvis = sorted(Jarvis(points))
    hull = sorted(monotone_chain(points))
    try:
        assert jarvis == hull
    except:
        print(jarvis)
        print("is different from")
    finally:
        print(hull)

if __name__ == '__main__':
    main()