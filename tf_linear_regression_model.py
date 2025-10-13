import tensorflow as tf
import numpy as np

# Generate some dummy data for linear regression
# y = 2 * x + 1 + noise
X_data = np.random.rand(100, 1).astype(np.float32)
y_data = 2 * X_data + 1 + np.random.randn(100, 1).astype(np.float32) * 0.1

# Create a simple linear regression model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=(1,))
])

# Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Train the model
print("Training the model...")
model.fit(X_data, y_data, epochs=50, verbose=0)

# Print the learned parameters
W, b = model.layers[0].get_weights()
print(f"Learned weight: {W[0][0]:.4f}")
print(f"Learned bias: {b[0]:.4f}")

# Save the model
model.save('linear_regression_model.h5')
print("Model saved as 'linear_regression_model.h5'")