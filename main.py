import numpy as np
import matplotlib.pyplot as plt
import torch
from torch import nn

np.random.seed(42)
torch.manual_seed(42)

noise = np.random.normal(0, 0.3, 100)

x = np.linspace(-1, 1, 100)
y = 4 * x - 1 + noise

plt.scatter(x, y)
plt.xlabel("Input")
plt.ylabel("Output")
plt.show()

X = torch.tensor(x, dtype=torch.float32).reshape(-1, 1)
Y = torch.tensor(y, dtype=torch.float32).reshape(-1, 1)

print(X.shape)
print(Y.shape)

model = nn.Linear(1, 1)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)

epochs = 200
loss_history = []

for epoch in range(epochs):
    predictions = model(X)

    loss = loss_fn(predictions, Y)

    optimizer.zero_grad()

    loss.backward()

    optimizer.step()

    loss_history.append(loss.item())

    if (epoch % 20 == 0):
        print(f"Epoch: {epoch}, Loss: {loss.item():.6f}")

with torch.no_grad():
    predictions = model(X).numpy()

plt.scatter(x, y, label="Training data")

plt.plot(
    x,
    predictions,
    color="red",
    label="AI prediction"
)

plt.legend()
plt.show()

plt.plot(loss_history)
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Training progress")
plt.show()

print("Weight:", model.weight.item())
print("Bias:", model.bias.item())

with torch.no_grad():
    new_input = torch.tensor([5.0])
    prediction = model(new_input)

print("Prediciton:", prediction.item())