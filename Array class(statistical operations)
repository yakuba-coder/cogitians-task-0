
import math
from collections import Counter

class Array:
    def __init__(self, X, Y):
        self.X = X
        self.Y = Y

    # Calculate Mean
    def mean(self, arr):
        return sum(arr) / len(arr)

    # Calculate Median
    def median(self, arr):
        arr = sorted(arr)
        n = len(arr)

        if n % 2 == 0:
            return (arr[n//2 - 1] + arr[n//2]) / 2
        else:
            return arr[n//2]

    # Calculate Mode
    def mode(self, arr):
        frequency = Counter(arr)
        max_freq = max(frequency.values())

        modes = [x for x, count in frequency.items()
                 if count == max_freq]

        if max_freq == 1:
            return "No mode"

        return modes

    # Calculate Variance (Population)
    def variance(self, arr):
        avg = self.mean(arr)

        return sum((x - avg) ** 2 for x in arr) / len(arr)

    # Calculate Standard Deviation
    def standard_deviation(self, arr):
        return math.sqrt(self.variance(arr))

    # Calculate Covariance (Population)
    def covariance(self):
        mean_x = self.mean(self.X)
        mean_y = self.mean(self.Y)

        n = len(self.X)

        return sum(
            (self.X[i] - mean_x) * (self.Y[i] - mean_y)
            for i in range(n)
        ) / n

    # Calculate Correlation
    def correlation(self):
        cov = self.covariance()

        sd_x = self.standard_deviation(self.X)
        sd_y = self.standard_deviation(self.Y)

        if sd_x == 0 or sd_y == 0:
            return "Correlation undefined"

        return cov / (sd_x * sd_y)

    # Display all statistical measures
    def display(self):
        print("\nStatistics of Input Array X:")
        print("Mean:", self.mean(self.X))
        print("Median:", self.median(self.X))
        print("Mode:", self.mode(self.X))
        print("Variance:", self.variance(self.X))
        print("Standard Deviation:",
              self.standard_deviation(self.X))

        print("\nStatistics of Output Array Y:")
        print("Mean:", self.mean(self.Y))
        print("Median:", self.median(self.Y))
        print("Mode:", self.mode(self.Y))
        print("Variance:", self.variance(self.Y))
        print("Standard Deviation:",
              self.standard_deviation(self.Y))

        print("\nRelationship between X and Y:")
        print("Covariance:", self.covariance())
        print("Correlation:", self.correlation())


# Main Program
X = list(map(float, input("Enter input array X: ").split()))
Y = list(map(float, input("Enter output array Y: ").split()))

if len(X) == 0 or len(Y) == 0:
    print("Arrays cannot be empty.")

elif len(X) != len(Y):
    print("X and Y must have equal lengths.")

else:
    obj = Array(X, Y)
    obj.display()
