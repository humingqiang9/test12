import tensorflow as tf
import numpy as np

# Generate some random data for demonstration
num_samples = 100
X = np.random.rand(num_samples).astype(np.float32)
# True parameters: y = 3.5 * x + 2.7
y = 3.5 * X + 2.7 + np.random.randn(num_samples).astype(np.float32) * 0.1

# Define the model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=(1,))
])

# Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Train the model
print("Training the model...")
model.fit(X, y, epochs=100, verbose=0)

print("Model training complete.")
print("Model weights (slope, bias):", model.get_weights())

# Example prediction
sample_input = np.array([0.5], dtype=np.float32)
prediction = model.predict(sample_input)
print(f"Prediction for input {sample_input[0]}: {prediction[0][0]}")
