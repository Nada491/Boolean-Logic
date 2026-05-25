# Boolean Logic Gates Visualization
# Grade 12 CS Project 

import numpy as np
import matplotlib.pyplot as plt

# Input values (truth table inputs)
A = np.array([0, 0, 1, 1])
B = np.array([0, 1, 0, 1])

# AND gate: 1 only if both A and B are 1
AND = A & B

# OR gate: 1 if A or B is 1
OR = A | B

# NOT gate: flips A values
NOT_A = 1 - A

# NAND gate: NOT(AND)
NAND = 1 - (A & B)

# NOR gate: NOT(OR)
NOR = 1 - (A | B)

# XOR gate: 1 if A and B are different
XOR = A ^ B

# XNOR gate: NOT XOR
XNOR = 1 - (A ^ B)

# Print truth table
print("A B AND OR NOT_A NAND NOR XOR XNOR")
for i in range(len(A)):
    print(A[i], B[i], AND[i], OR[i], NOT_A[i], NAND[i], NOR[i], XOR[i], XNOR[i])

# Visual representation
plt.figure()

plt.subplot(2, 4, 1)
plt.stem(AND)
plt.title("AND")

plt.subplot(2, 4, 2)
plt.stem(OR)
plt.title("OR")

plt.subplot(2, 4, 3)
plt.stem(NOT_A)
plt.title("NOT A")

plt.subplot(2, 4, 4)
plt.stem(NAND)
plt.title("NAND")

plt.subplot(2, 4, 5)
plt.stem(NOR)
plt.title("NOR")

plt.subplot(2, 4, 6)
plt.stem(XOR)
plt.title("XOR")

plt.subplot(2, 4, 7)
plt.stem(XNOR)
plt.title("XNOR")

plt.tight_layout()
plt.show()