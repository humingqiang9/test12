import torch
import torch.nn as nn
import torch.nn.functional as F

class BinaryClassifier(nn.Module):
    """
    A simple neural network for binary classification.
    It consists of two fully connected layers with a ReLU activation function,
    and a sigmoid activation function for the output.
    """
    def __init__(self, input_size=10):
        super(BinaryClassifier, self).__init__()
        self.fc1 = nn.Linear(input_size, 16)
        self.fc2 = nn.Linear(16, 1)
        # Sigmoid will be applied in the forward pass for numerical stability

    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        # Using F.sigmoid for numerical stability in forward pass
        return torch.sigmoid(x)

if __name__ == "__main__":
    # Example usage
    model = BinaryClassifier(input_size=10)
    print(model)
    
    # Create a dummy input batch of size (batch_size=3, input_features=10)
    dummy_input = torch.randn(3, 10)
    output = model(dummy_input)
    print(f"Output shape: {output.shape}") # Should be [3, 1]
    print(f"Output values: {output.flatten()}")