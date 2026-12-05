
import torch
import numpy as np

# 1. Create tensors

a = torch.tensor([1, 2, 3, 4])
b = torch.zeros(2, 3)
c = torch.ones(2, 3)
d = torch.arange(0, 10)
e = torch.randn(2, 3)

print("Tensor:", a)
print("Zeros:\n", b)
print("Ones:\n", c)
print("Arange:", d)
print("Random tensor:\n", e)


# 2. Shape, dtype and device

print("\nShape:", a.shape)
print("Dtype:", a.dtype)
print("Device:", a.device)


# 3. Slicing rows and columns

x = torch.arange(1, 13).view(3, 4)

print("\nOriginal tensor:\n", x)
print("First row:", x[0, :])
print("First column:", x[:, 0])
print("First two rows:\n", x[:2, :])


# 4. View and reshape

y = torch.arange(1, 13)

view_tensor = y.view(3, 4)
reshape_tensor = y.reshape(2, 6)

print("\nView:\n", view_tensor)
print("Reshape:\n", reshape_tensor)


# 5. Transpose

transposed = x.T

print("\nOriginal shape:", x.shape)
print("Transposed:\n", transposed)
print("Transposed shape:", transposed.shape)


# 6. Matrix multiplication

m1 = torch.randn(3, 4)
m2 = torch.randn(4, 2)

result1 = m1 @ m2
result2 = torch.matmul(m1, m2)

print("\nMatrix 1 shape:", m1.shape)
print("Matrix 2 shape:", m2.shape)
print("Result using @:\n", result1)
print("Result using matmul:\n", result2)
print("Result shape:", result1.shape)


# 7. NumPy to Tensor

numpy_array = np.array([10, 20, 30, 40])
tensor_from_numpy = torch.from_numpy(numpy_array)

print("\nNumPy array:", numpy_array)
print("PyTorch tensor:", tensor_from_numpy)


# 8. Tensor to NumPy

tensor_data = torch.tensor([5.0, 10.0, 15.0])
numpy_data = tensor_data.numpy()

print("\nPyTorch tensor:", tensor_data)
print("NumPy array:", numpy_data)


# 9. GPU or CPU

if torch.cuda.is_available():
    device = torch.device("cuda")
    print("\nGPU is available")
else:
    device = torch.device("cpu")
    print("\nGPU is not available. Using CPU")

tensor_device = torch.tensor([1, 2, 3]).to(device)

print("Device:", tensor_device.device)
print("Tensor:", tensor_device)


# 10. Final result

print("\n(3x4) @ (4x2) ->", result1.shape)
print("Device:", tensor_device.device)
