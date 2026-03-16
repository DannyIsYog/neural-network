import numpy as np

class neuron:
    def __init__(self, size_of_inputs):
        self.weights = np.random.normal(0, 0.01, size_of_inputs)
        self.bias = 0
    
    def sigmoid(self, z):
        return 1 / (1 + np.exp(-z))
    
    def compute(self, inputs):
        x = np.array(inputs)
        result = np.dot(self.weights, x) + self.bias

        return self.sigmoid(result)