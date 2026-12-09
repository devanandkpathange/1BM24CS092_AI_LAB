
import random
import math

N = 8

def calculate_cost(board):
    cost = 0

    for i in range(N):
        for j in range(i + 1, N):
            if (board[i] == board[j] or
                abs(board[i] - board[j]) == abs(i - j)):
                cost += 1

    return cost


def initialize():
    return [random.randint(0, N - 1) for _ in range(N)]


def display(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def simulated_annealing():
    current = initialize()

    T = 100.0
    cooling_rate = 0.99
    min_temp = 0.001

    while T > min_temp:
        current_cost = calculate_cost(current)

        if current_cost == 0:
            break

        next_state = current.copy()

        col = random.randint(0, N - 1)
        row = random.randint(0, N - 1)

        next_state[col] = row

        next_cost = calculate_cost(next_state)

        deltaE = current_cost - next_cost

        if deltaE > 0:
            current = next_state

        else:
            probability = math.exp(deltaE / T)

            if random.random() < probability:
                current = next_state

        T *= cooling_rate

    return current


solution = simulated_annealing()

print("Final Chessboard:")
display(solution)

cost = calculate_cost(solution)

print("\nNumber of attacking pairs:", cost)

if cost == 0:
    print("Solution Found!")
else:
    print("Solution Not Found. Try Again!")
