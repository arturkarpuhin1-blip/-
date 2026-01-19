
def create_board():
    """Создаёт и возвращает пустое поле 3x3.
       Пустая ячейка обозначается знаком '-' (как в вашем примере)."""
    return [['-' for _ in range(3)] for _ in range(3)]

def print_board(board):
    """Печатает поле с индексами строк и столбцов, например:
       "  0 1 2"
       "0 x o -"
       ...
    """
    print("  0 1 2")  # заголовок с номерами столбцов
    for i, row in enumerate(board):
        print(i, ' '.join(row))  # номер строки и содержимое строки

def check_winner(board):
    """Проверяет, есть ли победитель или ничья.
       Возвращает:
         'X'  - если выиграли X,
         'O'  - если выиграли O,
         'Draw' - если ничья,
         None - если игра продолжается.
    """

    for i in range(3):

        if board[i][0] == board[i][1] == board[i][2] != '-':
            return board[i][0]

        if board[0][i] == board[1][i] == board[2][i] != '-':
            return board[0][i]


    if board[0][0] == board[1][1] == board[2][2] != '-':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != '-':
        return board[0][2]

    if all(cell != '-' for row in board for cell in row):
        return 'Draw'


    return None

def get_player_move(player, board):
    while True:
        try:
            move = input(f"Игрок {player}, введите ход в формате 'строка столбец' (например: 0 2): ").strip()
            parts = move.split()
            if len(parts) != 2:
                print("Нужно ввести два числа через пробел, например: 1 2")
                continue
            row, col = int(parts[0]), int(parts[1])
        except ValueError:
            print("Нужно вводить целые числа. Попробуйте ещё раз.")
            continue


        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Координаты должны быть 0, 1 или 2. Попробуйте ещё раз.")
            continue


        if board[row][col] != '-':
            print("Эта клетка уже занята. Выберите другую.")
            continue

        return row, col

def main():
    board = create_board()
    current_player = 'X'  # X ходит первым
    print("Игра 'Крестики-нолики'. Ходы по индексам: строки и столбцы 0,1,2.")
    print_board(board)

    while True:
        row, col = get_player_move(current_player, board)
        board[row][col] = current_player  # делаем ход
        print_board(board)

        status = check_winner(board)
        if status == 'X' or status == 'O':
            print(f"Победил игрок {status}!")
            break
        elif status == 'Draw':
            print("Ничья!")
            break


        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    main()
