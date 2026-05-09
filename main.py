def spiral_order(matrix):
    result = []
    while matrix:
        result += matrix.pop(0)
        matrix  = list(zip(*matrix))[::-1]
    return result

def generate_spiral(n):
    matrix = [[0]*n for _ in range(n)]
    top, bottom, left, right = 0, n-1, 0, n-1
    num = 1
    while top <= bottom and left <= right:
        for i in range(left, right+1):   matrix[top][i]    = num; num+=1
        for i in range(top+1, bottom+1): matrix[i][right]  = num; num+=1
        for i in range(right-1, left-1, -1):
            if top < bottom:             matrix[bottom][i] = num; num+=1
        for i in range(bottom-1, top, -1):
            if left < right:             matrix[i][left]   = num; num+=1
        top+=1; bottom-=1; left+=1; right-=1
    return matrix

if __name__ == "__main__":
    m = [[1,2,3],[4,5,6],[7,8,9]]
    print("Spiral:", spiral_order(m))  # [1,2,3,6,9,8,7,4,5]

    print("\nSpiral matritsa (4x4):")
    for row in generate_spiral(4):
        print(row)
