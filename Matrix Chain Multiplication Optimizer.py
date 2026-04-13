import sys

def matrix_chain_order(p):
    """
    p: list of dimensions, where matrix Ai has dimensions p[i-1] x p[i]
    Returns: m (cost table), s (split table)
    """
    n = len(p) - 1  # number of matrices
    m = [[0] * (n + 1) for _ in range(n + 1)]
    s = [[0] * (n + 1) for _ in range(n + 1)]

    # l is chain length
    for l in range(2, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            m[i][j] = sys.maxsize
            for k in range(i, j):
                q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]
                if q < m[i][j]:
                    m[i][j] = q
                    s[i][j] = k
    return m, s

def print_optimal_parens(s, i, j):
    """
    Recursively reconstructs optimal parenthesization
    """
    if i == j:
        return f"A{i}"
    else:
        return "(" + print_optimal_parens(s, i, s[i][j]) + " x " + print_optimal_parens(s, s[i][j] + 1, j) + ")"

# Example usage
if __name__ == "__main__":
    # Example: matrices A1: 10x30, A2: 30x5, A3: 5x60
    p = [10, 30, 5, 60]
    m, s = matrix_chain_order(p)
    n = len(p) - 1
    print("Minimum number of multiplications:", m[1][n])
    print("Optimal order:", print_optimal_parens(s, 1, n))
