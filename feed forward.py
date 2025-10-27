# Feed Forward Neural Network in Python (without libraries)

import numpy as np

# Activation function: Sigmoid
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Derivative of sigmoid (used in backpropagation)
def sigmoid_derivative(x):
    return x * (1 - x)

# Input data (4 samples, 3 features)
inputs = np.array([[0, 0, 1],
                   [1, 1, 1],
                   [1, 0, 1],
                   [0, 1, 1]])

# Expected output (target)
expected_output = np.array([[0], [1], [1], [0]])

# Initialize weights randomly with mean 0
np.random.seed(42)
weights_input_hidden = 2 * np.random.random((3, 4)) - 1  # 3 inputs → 4 hidden neurons
weights_hidden_output = 2 * np.random.random((4, 1)) - 1  # 4 hidden → 1 output neuron

# Learning rate
lr = 0.1

# Training process (forward + backward propagation)
for epoch in range(10000):
    # Forward propagation
    hidden_input = np.dot(inputs, weights_input_hidden)
    hidden_output = sigmoid(hidden_input)

    final_input = np.dot(hidden_output, weights_hidden_output)
    final_output = sigmoid(final_input)

    # Calculate error
    error = expected_output - final_output

    # Backpropagation
    d_output = error * sigmoid_derivative(final_output)
    error_hidden = d_output.dot(weights_hidden_output.T)
    d_hidden = error_hidden * sigmoid_derivative(hidden_output)

    # Update weights
    weights_hidden_output += hidden_output.T.dot(d_output) * lr
    weights_input_hidden += inputs.T.dot(d_hidden) * lr

# Final output after training
print("Final output after training:")
print(final_output)
