import torch
import torch.nn as nn

# 1. Create MLP model
class MLP(nn.Module):
    def __init__(self):
        super().__init__()

        self.layer1 = nn.Linear(16, 32)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.2)
        self.layer2 = nn.Linear(32, 2)

    def forward(self, x):
        x = self.layer1(x)
        x = self.relu(x)
        x = self.dropout(x)
        x = self.layer2(x)
        return x


# 2. Create model and print summary
model = MLP()

print("Model:")
print(model)

# 3. Count parameters
total_parameters = sum(p.numel() for p in model.parameters())
print("\nTotal Parameters:", total_parameters)


# 4. Embedding
embedding = nn.Embedding(10, 4)

indices = torch.tensor([1, 2, 3, 4, 5])

output = embedding(indices)

print("\nEmbedding Output:")
print(output)
print("Embedding Output Shape:", output.shape)


# 5. BatchNorm1d
batch_norm = nn.BatchNorm1d(16)

data = torch.randn(8, 16)

normalized_data = batch_norm(data)

print("\nBatchNorm Output Shape:", normalized_data.shape)
print("Mean per feature:", normalized_data.mean(dim=0))
print("Std per feature:", normalized_data.std(dim=0, unbiased=False))


# 6. Train and Eval modes
model.train()
print("\nTraining Mode:", model.training)

model.eval()
print("Evaluation Mode:", model.training)