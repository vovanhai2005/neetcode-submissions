class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []

        # (0,0) , (0,1) , (1,1) , (1,0)
        # (0,0) , (0,1) , (0,2) , (1,2) , (2,2) , (2,1) , (2,0) , (1,0) , (1,1)
        # (0,0) , (0,1) , (0,2) , (0,3) , (1,3) , (2,3) , (3,3) , (3,2) , (3,1) , (3,0) , 

        # (0,3) , (1 , 2) 
        left, right = 0, len(matrix[0])
        top, bottom = 0 , len(matrix)

        while left < right and top < bottom:
            for i in range(left , right):
                res.append(matrix[top][i])
            top += 1
            print(res)

            for i in range(top, bottom):
                res.append(matrix[i][right - 1])
            right -=1
            print(res)

            if not (left < right and top < bottom):
                break

            for i in range(right - 1, left - 1, -1):
                res.append(matrix[bottom - 1][i])
            bottom -= 1
            print(res)

            for i in range(bottom - 1, top - 1, -1):
                res.append(matrix[i][left])
            left += 1
            print(res)
        
        return res