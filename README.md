📘 Matrix Chain Multiplication Optimizer
Overview
Matrix Chain Multiplication (MCM) is a classic Dynamic Programming problem.
This project provides a Python implementation that:

Computes the minimum number of scalar multiplications required.

Reconstructs the optimal parenthesization order for multiplying a chain of matrices.

Since matrix multiplication is associative, the order of multiplication can drastically affect computation cost. This optimizer ensures the most efficient order is chosen.

🚀 Features
Dynamic Programming solution for MCM.

Tracks both minimum cost and optimal split points.

Recursive reconstruction of multiplication order.

Easy to extend for any number of matrices.

📂 Project Structure
Code
matrix_chain/
│── matrix_chain.py   # Main implementation
│── README.md         # Documentation
🧮 Example
Suppose matrices have dimensions:

A1: 10 × 30

A2: 30 × 5

A3: 5 × 60

Input:

python
p = [10, 30, 5, 60]
Output:

Code
Minimum number of multiplications: 27000
Optimal order: (A1 x (A2 x A3))
⚙️ Usage
Clone or download the repository.

Run the script:

bash
python matrix_chain.py
Modify the p array in matrix_chain.py to test different matrix dimensions.

📌 Code Snippet
python
p = [10, 30, 5, 60]  # Example dimensions
m, s = matrix_chain_order(p)
n = len(p) - 1
print("Minimum number of multiplications:", m[1][n])
print("Optimal order:", print_optimal_parens(s, 1, n))
🛠️ Future Enhancements
Accept matrix dimensions via user input or file input.

Add visualization of the DP table.

Extend to handle parallel computation for large chains.

📖 References
Cormen, Leiserson, Rivest, and Stein – Introduction to Algorithms (CLRS).

