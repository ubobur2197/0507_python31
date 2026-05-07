class Fibonacci:
    def __init__(self):
        self.memo = {0: 0, 1: 1}

    def fib(self, n):
        if n not in self.memo:
            self.memo[n] = self.fib(n-1) + self.fib(n-2)
        return self.memo[n]

    def optimize_fib(self, n):
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n+1):
            a, b = b, a + b
        return b

    def matrix_fib(self, n):
        if n == 0:
            return 0
        if n == 1:
            return 1
        matrix = [[1, 1], [1, 0]]
        return self.matrix_multiply(matrix, n-1)[0][0]

    def matrix_multiply(self, a, b):
        result = [[0, 0], [0, 0]]
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    result[i][j] += a[i][k] * b[k][j]
        return result

    def fast_fib(self, n):
        if n <= 1:
            return n
        a, b = 0, 1
        while n > 1:
            a, b = b, a + b
            n -= 1
        return b

    def fib_list(self, n):
        fib_list = [0, 1]
        while len(fib_list) < n+1:
            fib_list.append(fib_list[-1] + fib_list[-2])
        return fib_list

    def fib_tuple(self, n):
        fib_tuple = (0, 1)
        while len(fib_tuple) < n+1:
            fib_tuple += (fib_tuple[-1] + fib_tuple[-2],)
        return fib_tuple

def main():
    fib = Fibonacci()
    print(fib.fib(10))
    print(fib.optimize_fib(10))
    print(fib.matrix_fib(10))
    print(fib.fast_fib(10))
    print(fib.fib_list(10))
    print(fib.fib_tuple(10))

if __name__ == "__main__":
    main()