
import numpy as np
import ast


class DataAnalysis:

    def __init__(self):
        self.arr = np.array([])

    def create_array(self):
        print("\n1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        try:
            choice = int(input("Enter choice: "))

            if choice == 1:
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                if not values:
                    print("Enter at least one number!")
                    return
                self.arr = np.array(values)

            elif choice == 2:
                rows = int(input("Enter rows: "))
                cols = int(input("Enter columns: "))

                if rows <= 0 or cols <= 0:
                    print("Rows and columns must be positive!")
                    return

                values = list(map(float, input("Enter numbers separated by spaces: ").split()))

                if len(values) != rows * cols:
                    print("Number of values does not match dimensions!")
                    return

                self.arr = np.array(values).reshape(rows, cols)

            elif choice == 3:
                values = ast.literal_eval(input("Enter 3D list: "))
                self.arr = np.array(values, dtype=float)

                if self.arr.ndim != 3 or self.arr.size == 0:
                    print("Please enter a valid 3D array!")
                    self.arr = np.array([])
                    return

            else:
                print("Invalid choice!")
                return

            print("Array created successfully!")
            print(self.arr)
            print("Dimensions:", self.arr.ndim)

        except (ValueError, SyntaxError):
            print("Invalid input! Please enter correct values.")

    def access_array(self):
        index = int(input("Enter index: "))
        try:
            print("Element:", self.arr.flat[index])
        except IndexError:
            print("Invalid index!")

    def slicing(self):
        start = int(input("Enter start: "))
        end = int(input("Enter end: "))
        print("Sliced Array:", self.arr.flat[start:end])

    def combine(self):
        values = list(map(float, input("Enter another array: ").split()))
        b = np.array(values)
        print("Combined Array:", np.concatenate((self.arr.flatten(), b)))

    def split_array(self):
        parts = int(input("Enter number of parts: "))
        if parts > 0:
            print("Split Array:", np.array_split(self.arr, parts))
        else:
            print("Invalid number of parts!")

    def operations(self):
        values = list(map(float, input("Enter another array: ").split()))
        b = np.array(values)

        if self.arr.size != b.size:
            print("Both arrays must have equal elements!")
            return

        b = b.reshape(self.arr.shape)

        print("Addition:", self.arr + b)
        print("Subtraction:", self.arr - b)
        print("Multiplication:", self.arr * b)

        if np.any(b == 0):
            print("Division: Cannot divide by zero!")
        else:
            print("Division:", self.arr / b)

    def matrix_operations(self):
        if self.arr.ndim != 2:
            print("Create a 2D array first!")
            return

        b = np.array(ast.literal_eval(input("Enter another 2D array: ")), dtype=float)

        if b.ndim != 2:
            print("Enter a valid 2D array!")
            return

        if self.arr.shape[1] == b.shape[0]:
            print("Dot Product:", np.dot(self.arr, b))
            print("Matrix Multiplication:", np.matmul(self.arr, b))
        else:
            print("Matrix dimensions do not match!")

    def sort_array(self):
        print("1. Ascending")
        print("2. Descending")

        choice = int(input("Enter choice: "))

        if choice == 1:
            print("Sorted:", np.sort(self.arr, axis=None))
        elif choice == 2:
            print("Sorted:", np.sort(self.arr, axis=None)[::-1])
        else:
            print("Invalid choice!")

    def search_filter(self):
        value = float(input("Enter value to search: "))
        print("Positions:", np.where(self.arr == value))

        threshold = float(input("Enter threshold: "))
        print("Filtered Array:", self.arr[self.arr > threshold])

    def aggregation(self):
        print("Sum:", np.sum(self.arr))
        print("Mean:", np.mean(self.arr))
        print("Median:", np.median(self.arr))
        print("Standard Deviation:", np.std(self.arr))

    def statistics(self):
        print("Minimum:", np.min(self.arr))
        print("Maximum:", np.max(self.arr))
        print("25th Percentile:", np.percentile(self.arr, 25))
        print("50th Percentile:", np.percentile(self.arr, 50))
        print("75th Percentile:", np.percentile(self.arr, 75))

    def correlation(self):
        a = self.arr.flatten()
        b = np.array(list(map(float, input("Enter another array: ").split())))

        if len(a) == len(b) and len(a) > 1:
            print("Correlation:", np.corrcoef(a, b)[0, 1])
        else:
            print("Arrays must have equal lengths greater than 1!")

    def __calculate(self, value):
        return value ** 2

    def private_demo(self):
        print("Square of sum:", self.__calculate(np.sum(self.arr)))

    @classmethod
    def information(cls):
        print("Number Analyzer - NumPy Toolkit")

    @staticmethod
    def welcome():
        print("Welcome to Number Analyzer!")


def main():

    obj = DataAnalysis()

    DataAnalysis.welcome()
    DataAnalysis.information()

    while True:

        print("\n===== NUMBER ANALYZER =====")
        print("1. Create Array")
        print("2. Access Element")
        print("3. Slicing")
        print("4. Combine Arrays")
        print("5. Split Array")
        print("6. Mathematical Operations")
        print("7. Matrix Operations")
        print("8. Sort Array")
        print("9. Search and Filter")
        print("10. Aggregation")
        print("11. Statistical Analysis")
        print("12. Correlation")
        print("13. Private Method Demo")
        print("14. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == '1':
                obj.create_array()

            elif choice == '14':
                print("Thank you for using Number Analyzer!")
                break

            elif obj.arr.size == 0:
                print("Please create an array first!")

            elif choice == '2':
                obj.access_array()

            elif choice == '3':
                obj.slicing()

            elif choice == '4':
                obj.combine()

            elif choice == '5':
                obj.split_array()

            elif choice == '6':
                obj.operations()

            elif choice == '7':
                obj.matrix_operations()

            elif choice == '8':
                obj.sort_array()

            elif choice == '9':
                obj.search_filter()

            elif choice == '10':
                obj.aggregation()

            elif choice == '11':
                obj.statistics()

            elif choice == '12':
                obj.correlation()

            elif choice == '13':
                obj.private_demo()

            else:
                print("Invalid choice! Try again.")

        except (ValueError, SyntaxError, IndexError) as e:
            print("Invalid input! Please try again.")


if __name__ == "__main__":
    main()
