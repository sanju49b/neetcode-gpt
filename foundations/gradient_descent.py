class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        i = 0
        current_value = init
        while i < iterations:
            current_value = current_value - learning_rate * (2 * current_value)
            i +=1
        return round(current_value,5)
