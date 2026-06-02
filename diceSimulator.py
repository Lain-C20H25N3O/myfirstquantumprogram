from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

from sortedcontainers import SortedDict

import math

qc = QuantumCircuit(3, 3)


amps = [
    0, # |000>
   1 / math.sqrt(6),   # |001>
    1 / math.sqrt(6),   # |010>
    1 / math.sqrt(6),   # |011>
    1 / math.sqrt(6),   # |100>
    1 / math.sqrt(6),   # |101>
    1 / math.sqrt(6),   # |110>
    0  # |111>
]

qc.initialize(amps, [0,1,2])
qc.measure([0,1,2], [0,1,2])


sim = AerSimulator()
compiled = transpile(qc, sim)
result = sim.run(compiled, shots=100,memory=True).result()
counts = result.get_counts()
counts = SortedDict(counts)

for i in counts:
    print("|", i, ">\t", counts[i])
