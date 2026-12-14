#Convert the NumPy array to a SciPy sparse matrix in CSR format
#Only the nonzero entries are stared
import numpy as np
from scipy import sparse

eye = np.eye(4)
sparse_matrix = sparse.csr_matrix(eye)

print("\nSciPy sparse CSR matrix:\n{}".format(sparse_matrix))