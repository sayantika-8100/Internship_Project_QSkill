import numpy as np

def input_matrix(rows, cols):
    print(f"\nEnter {rows * cols} elements:")

    elements = []

    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))

        while len(row) != cols:
            print(f"Please enter exactly {cols} values.")
            row = list(map(float, input(f"Row {i+1}: ").split()))

        elements.append(row)

    return np.array(elements)


def display_matrix(matrix, title):
    print(f"\n{title}")
    print("-" * 30)
    print(matrix)
    print("-" * 30)


while True:

    print("\n===== MATRIX OPERATIONS TOOL =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == '1':

        rows = int(input("Rows: "))
        cols = int(input("Columns: "))

        print("\nMatrix A")
        A = input_matrix(rows, cols)

        print("\nMatrix B")
        B = input_matrix(rows, cols)

        result = A + B

        display_matrix(result, "Addition Result")

    elif choice == '2':

        rows = int(input("Rows: "))
        cols = int(input("Columns: "))

        print("\nMatrix A")
        A = input_matrix(rows, cols)

        print("\nMatrix B")
        B = input_matrix(rows, cols)

        result = A - B

        display_matrix(result, "Subtraction Result")

    elif choice == '3':

        r1 = int(input("Rows of Matrix A: "))
        c1 = int(input("Columns of Matrix A: "))

        print("\nMatrix A")
        A = input_matrix(r1, c1)

        r2 = int(input("\nRows of Matrix B: "))
        c2 = int(input("Columns of Matrix B: "))

        print("\nMatrix B")
        B = input_matrix(r2, c2)

        if c1 == r2:

            result = np.dot(A, B)

            display_matrix(result, "Multiplication Result")

        else:
            print("\nMatrix multiplication not possible!")

    elif choice == '4':

        rows = int(input("Rows: "))
        cols = int(input("Columns: "))

        matrix = input_matrix(rows, cols)

        result = matrix.T

        display_matrix(result, "Transpose Matrix")

    elif choice == '5':

        n = int(input("Enter order of square matrix: "))

        matrix = input_matrix(n, n)

        determinant = np.linalg.det(matrix)

        print("\nDeterminant =", determinant)

    elif choice == '6':

        print("\nThank you for using Matrix Operations Tool!")
        break

    else:
        print("\nInvalid Choice!")