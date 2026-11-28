
class Matrix:
    def __init__(self, data):
        self.data = data

    # Display matrix
    def display(self):
        for row in self.data:
            print(row)

    # Calculate transpose
    def transpose(self):
        result = [[self.data[j][i] for j in range(3)]
                  for i in range(3)]

        print("Transpose of Matrix:")
        for row in result:
            print(row)

    # Calculate determinant
    def determinant(self):
        a = self.data

        return (
            a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0])
        )

    # Calculate inverse
    def inverse(self):
        det = self.determinant()

        if det == 0:
            print("Inverse does not exist.")
            return

        a = self.data

        cofactors = [
            [a[1][1]*a[2][2] - a[1][2]*a[2][1],
             -(a[1][0]*a[2][2] - a[1][2]*a[2][0]),
             a[1][0]*a[2][1] - a[1][1]*a[2][0]],

            [-(a[0][1]*a[2][2] - a[0][2]*a[2][1]),
             a[0][0]*a[2][2] - a[0][2]*a[2][0],
             -(a[0][0]*a[2][1] - a[0][1]*a[2][0])],

            [a[0][1]*a[1][2] - a[0][2]*a[1][1],
             -(a[0][0]*a[1][2] - a[0][2]*a[1][0]),
             a[0][0]*a[1][1] - a[0][1]*a[1][0]]
        ]

        # Transpose of cofactor matrix (adjoint)
        adj = [[cofactors[j][i] for j in range(3)]
               for i in range(3)]

        result = [[adj[i][j] / det for j in range(3)]
                  for i in range(3)]

        print("Inverse of Matrix:")
        for row in result:
            print(row)

    # Matrix multiplication
    def multiply(self, other):
        result = [[0 for j in range(3)] for i in range(3)]

        for i in range(3):
            for j in range(3):
                for k in range(3):
                    result[i][j] += (
                        self.data[i][k] * other.data[k][j]
                    )

        print("Multiplication Result:")
        for row in result:
            print(row)


# Main Program
print("Enter first 3x3 matrix:")
A = []

for i in range(3):
    row = list(map(int, input().split()))
    A.append(row)

print("Enter second 3x3 matrix:")
B = []

for i in range(3):
    row = list(map(int, input().split()))
    B.append(row)

M1 = Matrix(A)
M2 = Matrix(B)

print("\nFirst Matrix:")
M1.display()

M1.transpose()
M1.inverse()
M1.multiply(M2)
