import torch
import torch.nn as nn
import torch.optim as optim

# --- Data ---
X = torch.tensor([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=torch.float32)
y = torch.tensor([[0], [1], [1], [0]], dtype=torch.float32)  # XOR truth table


# --- Model ---
class XORNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(2, 4),  # 2 inputs, 4 hidden units
            nn.ReLU(),
            nn.Linear(4, 1),  # 4 hidden, 1 output
            nn.Sigmoid(),  # output between 0 and 1
        )

    def forward(self, x):
        return self.net(x)


model = XORNet()

# --- Loss and optimizer ---
criterion = nn.BCELoss()  # binary cross entropy for binary classification
optimizer = optim.Adam(model.parameters(), lr=0.01)

# --- Training loop ---
for epoch in range(1000):
    optimizer.zero_grad()  # clear gradients from last step
    y_pred = model(X)  # forward pass
    loss = criterion(y_pred, y)  # compute loss
    loss.backward()  # backprop, computes gradients
    optimizer.step()  # update weights

    if epoch % 100 == 0:
        print(f"Epoch {epoch} Loss: {loss.item():.4f}")

# --- Evaluate ---
with torch.no_grad():  # no_grad skips gradient tracking, saves memory
    preds = model(X)
    predicted = (preds > 0.5).float()  # threshold at 0.5
    print("\nPredictions:")
    for i in range(len(X)):
        print(f"{X[i].tolist()} => {predicted[i].item()} (expected {y[i].item()})")
