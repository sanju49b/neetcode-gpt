import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array of logits
        # Hint: subtract max(z) for numerical stability before computing exp
        # return np.round(your_answer, 4)
        exp_values = []
        compute_sum = 0
        max_value = max(z)
        x = []
        for values in z:
            exp_val = math.exp(values-max_value)
            compute_sum += exp_val
            exp_values.append(exp_val)
        for i in exp_values:
            x.append(round(i/compute_sum,4))
        return x        





