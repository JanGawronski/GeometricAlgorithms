def det(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
    """Calculate the determinant of three points. Returns a positive value if the points are in counter-clockwise order, a negative value if the points are in clockwise order, and 0 if the points are collinear."""
    return a[0] * b[1] + a[1] * c[0] + b[0] * c[1] - b[1] * c[0] - a[0] * c[1] - a[1] * b[0]

def Jarvis(points):

    epsilon = 10**-12

    min_y = min(points, key=lambda x: x[1])[1]

    min_y_points = []
    for point in points:
        if point[1] == min_y:
            min_y_points.append(point)
    
    min_x = min(min_y_points, key=lambda x: x[0])[0]

    convex_hull = [(min_x, min_y)]
    

    min_angle = 2
    convex_hull.append((0,0))
    
    for x, y in points:
        if x == min_x and y == min_y:
            continue
 
        determinant = det((x, y), (min_x, min_y), (min_x + 1, min_y))
        angle = 0

        if y != min_y:
            angle = determinant / ((x-min_x)**2 + (y-min_y)**2)**.5
        
        if x < min_x:
            angle = 2 - angle
        
        if angle < min_angle or abs(angle - min_angle) < epsilon and (x-min_x)**2 + (y-min_y)**2 > (convex_hull[-1][0]-min_x)**2 + (convex_hull[-1][1]-min_y)**2:
            min_angle = angle
            convex_hull[-1] = (x, y)


    while convex_hull[-1] != convex_hull[0]:
        rightmost_point = (min_x, min_y)
        for point in points:
            if point == rightmost_point or point == convex_hull[-1]:
                continue

            determinant = det(convex_hull[-1], rightmost_point, point)
            productOfVectorsLength = ((convex_hull[-1][0] - rightmost_point[0]) ** 2 + (convex_hull[-1][1] - rightmost_point[1])**2)**.5 * ((rightmost_point[0] - point[0]) ** 2 + (rightmost_point[1] - point[1]) ** 2)**.5
            
            if determinant / abs(productOfVectorsLength) < -epsilon or abs(determinant / productOfVectorsLength) < epsilon and ((point[0] - convex_hull[-1][0])**2 + (point[1] - convex_hull[-1][1])**2) > (convex_hull[-1][0] - rightmost_point[0])**2 + (convex_hull[-1][1] - rightmost_point[1])**2:
                rightmost_point = point
                          
        convex_hull.append(rightmost_point)
    
    return convex_hull[:-1]
