import random

def generate_and_save_matrices(matrix_size, block, output_file):
    print(f"Генерація двох матриць розміром: {matrix_size}x{matrix_size}...")
    try:
        with open(output_file, 'w') as f:
            f.write(str(matrix_size) + '\n') 
            f.write(str(block) + '\n') 

            for _ in range(matrix_size): 
                row = [random.randint(0, 9) for _ in range(matrix_size)]
                f.write(' '.join(map(str, row)) + '\n')

            for _ in range(matrix_size): 
                row = [random.randint(0, 9) for _ in range(matrix_size)]
                f.write(' '.join(map(str, row)) + '\n')

        print(f"Матриці успішно згенеровані у файл '{output_file}'.")

    except IOError as e:
        print(f"Помилка під час запису у файл '{output_file}'. {e}.")


if __name__ == "__main__":
    block_size = 16

    generate_and_save_matrices(496, block_size, "input_496.txt")

    generate_and_save_matrices(816, block_size, "input_816.txt")

    generate_and_save_matrices(1008, block_size, "input_1008.txt")

    generate_and_save_matrices(1296, block_size, "input_1296.txt")
