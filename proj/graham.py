from orientantion import det
from functools import cmp_to_key

def Graham(points):

    epsilon = 10**-12

    min_y = min(points, key=lambda x: x[1])[1]

    min_y_points = []
    for point in points:
        if point[1] == min_y:
            min_y_points.append(point)
    
    min_x = min(min_y_points, key=lambda x: x[0])[0]


    temp_points = []

    for point in points:
        if point == (min_x, min_y):
            continue
        temp_points.append(point)

    points = temp_points

    def cmp(point1, point2):
        nonlocal epsilon
        nonlocal min_x
        nonlocal min_y

        if (min_x, min_y) == point1 or point1 == point2 or (min_x, min_y) == point2:
            return 0

        determinant = det((min_x, min_y), point1, point2)
        product_of_lengths_of_vectors = ((min_x - point1[0])**2 + (min_y - point1[1])**2)**.5 * ((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)**.5
        
        if determinant / abs(product_of_lengths_of_vectors) < -epsilon:
            return 1
        
        if determinant / abs(product_of_lengths_of_vectors) > epsilon:
            return -1
        
        return 0
    
    sorted_points = sorted(points, key = cmp_to_key(cmp))

    points.append((min_x, min_y))


    temp_points = [sorted_points[0]]

    for i in range(1, len(sorted_points)):
        determinant = det((min_x, min_y), temp_points[-1], sorted_points[i])
        productOfVectorsLength = ((min_x - temp_points[-1][0]) ** 2 + (min_y - temp_points[-1][1])**2)**.5 * ((temp_points[-1][0] - sorted_points[i][0]) ** 2 + (temp_points[-1][1] - sorted_points[i][1]) ** 2)**.5
        
        if abs(determinant / productOfVectorsLength) < epsilon:
            if (min_x - temp_points[-1][0])**2 + (min_y - temp_points[-1][1])**2 < (min_x - sorted_points[i][0])**2 + (min_y - sorted_points[i][1])**2:
                temp_points[-1] = sorted_points[i]

        else:
            temp_points.append(sorted_points[i])
    
    sorted_points = temp_points


    steps = [(min_x, min_y), sorted_points[0]]
    stack = [(min_x, min_y), sorted_points[0]]


    for x, y in sorted_points[1:]:
        stack.append((x, y))
        steps.append(("c", (x, y)))

        determinant = det(stack[-3], stack[-2], stack[-1])
        productOfVectorsLength = ((stack[-3][0] - stack[-2][0]) ** 2 + (stack[-3][1] - stack[-2][1])**2)**.5 * ((stack[-2][0] - stack[-1][0]) ** 2 + (stack[-2][1] - stack[-1][1]) ** 2)**.5
            
        while determinant / abs(productOfVectorsLength) < epsilon:
            stack.pop()
            stack.pop()
            steps.append("r")
            stack.append((x, y))
            steps.append(("c", (x, y)))

            determinant = det(stack[-3], stack[-2], stack[-1])
            productOfVectorsLength = ((stack[-3][0] - stack[-2][0]) ** 2 + (stack[-3][1] - stack[-2][1])**2)**.5 * ((stack[-2][0] -stack[-1][0]) ** 2 + (stack[-2][1] - stack[-1][1]) ** 2)**.5
            
        
        steps.append((x,y))

    steps.append((min_x, min_y))

    return steps, stack