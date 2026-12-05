import torch

# 1. Create tensors
w = torch.tensor(1.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)

# 2. Calculate loss
loss = (w * 2 + b - 10) ** 2

# 3. Backpropagation
loss.backward()

print("w.grad =", w.grad.item())
print("b.grad =", b.grad.item())

# 4. Manual gradient descent using autograd
w = torch.tensor(1.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)

learning_rate = 0.01

for step in range(30):
    loss = (w * 2 + b - 10) ** 2

    loss.backward()

    with torch.no_grad():
        w -= learning_rate * w.grad
        b -= learning_rate * b.grad

    w.grad.zero_()
    b.grad.zero_()

    print(f"Step {step + 1}: Loss = {loss.item():.4f}, w = {w.item():.4f}, b = {b.item():.4f}")

# 5. Show what happens without zeroing gradients
w = torch.tensor(1.0, requires_grad=True)

for step in range(3):
    loss = (w * 2 - 10) ** 2
    loss.backward()

    print(f"Step {step + 1}: w.grad = {w.grad.item()}")

# 6. Detach example
x = torch.tensor(5.0, requires_grad=True)
y = x * 2
z = y.detach()

print("Original tensor:", y)
print("Detached tensor:", z)
print("Detached requires_grad:", z.requires_grad)