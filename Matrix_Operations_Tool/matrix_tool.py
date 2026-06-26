import numpy as np


def input_matrix(name):

    rows = int(input(f"\nEnter rows of {name}: "))
    cols = int(input(f"Enter columns of {name}: "))

    matrix = []

    print(f"\nEnter values row-wise for {name}:")

    for i in range(rows):

        row = list(
            map(
                float,
                input().split()
            )
        )

        matrix.append(row)

    return np.array(matrix)


while True:

    print("\n===== MATRIX OPERATIONS TOOL =====")

    print("1 Addition")
    print("2 Subtraction")
    print("3 Multiplication")
    print("4 Transpose")
    print("5 Determinant")
    print("6 Exit")

    choice = input("\nChoose: ")

    if choice in ["1", "2", "3"]:

        A = input_matrix("Matrix A")
        B = input_matrix("Matrix B")

    elif choice in ["4", "5"]:

        A = input_matrix("Matrix")



    try:

        if choice == "1":

            result = A + B

            print("\nResult:\n", result)



        elif choice == "2":

            result = A - B

            print("\nResult:\n", result)



        elif choice == "3":

            result = np.matmul(A, B)

            print("\nResult:\n", result)



        elif choice == "4":

            result = A.T

            print("\nTranspose:\n", result)



        elif choice == "5":

            result = np.linalg.det(A)

            print("\nDeterminant =", result)



        elif choice == "6":

            print("\nProgram Closed")
            break



        else:

            print("\nInvalid Option")


    except Exception as e:

        print("\nError:", e)