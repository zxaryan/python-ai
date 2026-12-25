import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# =============================================
# 1. Basic Tensor Operations
# =============================================
print("\n=== 1. Basic Tensor Operations ===")

# Create tensors
a = tf.constant(5, name="input_a")
b = tf.constant(3, name="input_b")
c = tf.multiply(a, b, name="multiply_c")
d = tf.add(a, b, name="add_d")
e = tf.add(c, d, name="add_e")

# Print tensors (in eager execution, values are computed immediately)
print(f"a: {a.numpy()}")
print(f"b: {b.numpy()}")
print(f"a * b = c: {c.numpy()}")
print(f"a + b = d: {d.numpy()}")
print(f"c + d = e: {e.numpy()}")

# =============================================
# 2. Variables and Automatic Differentiation
# =============================================
print("\n=== 2. Variables and Gradients ===")

# Create trainable variables
x = tf.Variable(3.0, name="x")
y = tf.Variable(2.0, name="y")

# Define a function with variables
def compute_function(x, y):
    return x**2 + y**2 + x*y + 10

# Compute gradients automatically
with tf.GradientTape() as tape:
    f = compute_function(x, y)

gradients = tape.gradient(f, [x, y])
print(f"Function value at x={x.numpy()}, y={y.numpy()}: {f.numpy()}")
print(f"Gradient wrt x: {gradients[0].numpy()}")
print(f"Gradient wrt y: {gradients[1].numpy()}")

# =============================================
# 3. Simple Linear Regression
# =============================================
print("\n=== 3. Linear Regression Example ===")

# Generate synthetic data
np.random.seed(42)
X = np.linspace(0, 10, 100)
y = 2*X + 1 + np.random.randn(100)*2  # y = 2x + 1 + noise

# Convert to tensors
X_tensor = tf.constant(X, dtype=tf.float32)
y_tensor = tf.constant(y, dtype=tf.float32)

# Initialize model parameters
W = tf.Variable(np.random.randn(), name="weight")
b = tf.Variable(np.random.randn(), name="bias")

# Define linear model
def linear_regression(x):
    return W * x + b

# Define loss function (MSE)
def mean_squared_error(y_true, y_pred):
    return tf.reduce_mean(tf.square(y_true - y_pred))

# Training parameters
learning_rate = 0.01
epochs = 200

# Training loop
for epoch in range(epochs):
    with tf.GradientTape() as tape:
        y_pred = linear_regression(X_tensor)
        loss = mean_squared_error(y_tensor, y_pred)
    
    # Compute gradients
    gradients = tape.gradient(loss, [W, b])
    
    # Update parameters
    W.assign_sub(learning_rate * gradients[0])
    b.assign_sub(learning_rate * gradients[1])
    
    if epoch % 20 == 0:
        print(f"Epoch {epoch:3d}: W = {W.numpy():.2f}, b = {b.numpy():.2f}, loss = {loss.numpy():.2f}")

# Final results
print(f"\nFinal parameters: W = {W.numpy():.2f}, b = {b.numpy():.2f}")

# Plot results
plt.figure(figsize=(10, 5))
plt.scatter(X, y, label='Original data')
plt.plot(X, linear_regression(X_tensor), color='red', label='Fitted line')
plt.title('Linear Regression with TensorFlow')
plt.xlabel('X')
plt.ylabel('y')
plt.legend()
plt.show()