import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

# Generate synthetic data for linear regression
# y = 2x + 1 + noise
np.random.seed(42)
X_data = np.random.rand(100, 1).astype(np.float32)
y_data = 2 * X_data + 1 + 0.1 * np.random.randn(100, 1).astype(np.float32)

# Define the model using Keras Sequential API
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=(1,))
])

# Compile the model
model.compile(optimizer='sgd', loss='mean_squared_error')

# Print model summary
model.summary()

# Train the model
print("Training the model...")
history = model.fit(X_data, y_data, epochs=100, verbose=0)

# Get the learned parameters
W, b = model.layers[0].get_weights()
print(f"Learned weight: {W[0][0]:.4f}")
print(f"Learned bias: {b[0]:.4f}")

# Plot the loss over epochs
plt.plot(history.history['loss'])
plt.title('Model Loss Over Epochs')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.show()

# Make a prediction on a new value
new_X = np.array([[0.5]], dtype=np.float32)
prediction = model.predict(new_X)
print(f"Prediction for x=0.5: {prediction[0][0]:.4f}")