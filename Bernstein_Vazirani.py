from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# Bernstein–Vazirani algorithm: recover a hidden 4-bit string.
secret = "1011"
n = len(secret)
ancilla = n
qc = QuantumCircuit(n + 1, n)

# Prepare ancilla in |-> and input register in equal superposition.
qc.x(ancilla)
qc.h(range(n + 1))

# Build the oracle. Qiskit uses little-endian qubit indexing,
# so reverse the displayed secret string when mapping bits to qubits.
for qubit, bit in enumerate(reversed(secret)):
    if bit == "1":
        qc.cx(qubit, ancilla)

# Interference reveals the secret string.
qc.h(range(n))
qc.measure(range(n), range(n))

print(qc.draw())
simulator = AerSimulator()
compiled = transpile(qc, simulator)
result = simulator.run(compiled, shots=2048).result()
counts = result.get_counts(compiled)
print("Secret string:", secret)
print("Measurement counts:", counts)

plt.bar(counts.keys(), counts.values())
plt.xlabel("Recovered bitstring")
plt.ylabel("Count")
plt.title("Bernstein–Vazirani Results")
plt.tight_layout()
plt.savefig("bv_histogram.png", dpi=200)
plt.show()
