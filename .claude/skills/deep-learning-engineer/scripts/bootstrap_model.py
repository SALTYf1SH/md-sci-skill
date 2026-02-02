#!/usr/bin/env python3
"""
Bootstrap Deep Learning Project
-------------------------------
Creates a standard boilerplate for PyTorch projects:
- src/model.py
- src/dataset.py
- train.py
"""

import argparse
import sys
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Bootstrap a Deep Learning project structure.")
    parser.add_argument("--project-dir", default=".", help="Root of the project.")
    
    args = parser.parse_args()
    
    project_dir = Path(args.project_dir).resolve()
    src_dir = project_dir / "src"
    src_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. model.py
    model_path = src_dir / "model.py"
    if not model_path.exists():
        with model_path.open("w") as f:
            f.write("""import torch
import torch.nn as nn

class Model(nn.Module):
    def __init__(self, input_dim=784, num_classes=10):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, 128),
            nn.ReLU(),
            nn.Linear(128, num_classes)
        )
        
    def forward(self, x):
        return self.net(x)

if __name__ == "__main__":
    # Sanity Check
    model = Model()
    x = torch.randn(2, 784)
    y = model(x)
    print(f"Output shape: {y.shape}")
""")
        print(f"Created {model_path}")

    # 2. dataset.py
    dataset_path = src_dir / "dataset.py"
    if not dataset_path.exists():
        with dataset_path.open("w") as f:
            f.write("""import torch
from torch.utils.data import Dataset, DataLoader

class RandomDataset(Dataset):
    def __init__(self, size=100, dim=784, num_classes=10):
        self.data = torch.randn(size, dim)
        self.labels = torch.randint(0, num_classes, (size,))
        
    def __len__(self):
        return len(self.data)
        
    def __getitem__(self, idx):
        return self.data[idx], self.labels[idx]

def get_dataloaders(batch_size=32):
    train_ds = RandomDataset(size=1000)
    val_ds = RandomDataset(size=200)
    
    train_dl = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_dl = DataLoader(val_ds, batch_size=batch_size, shuffle=False)
    
    return train_dl, val_dl
""")
        print(f"Created {dataset_path}")

    # 3. train.py
    train_path = project_dir / "train.py"
    if not train_path.exists():
        with train_path.open("w") as f:
            f.write("""import torch
import torch.nn as nn
import torch.optim as optim
import csv
from pathlib import Path
from src.model import Model
from src.dataset import get_dataloaders

def train(epochs=5, lr=0.001):
    # Setup
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")
    
    model = Model().to(device)
    optimizer = optim.Adam(model.parameters(), lr=lr)
    criterion = nn.CrossEntropyLoss()
    
    train_dl, val_dl = get_dataloaders()
    
    # Logging
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)
    csv_path = results_dir / "metrics.csv"
    
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["epoch", "train_loss", "val_loss", "val_acc"])
        
        for epoch in range(1, epochs+1):
            # Train
            model.train()
            train_loss = 0.0
            for x, y in train_dl:
                x, y = x.to(device), y.to(device)
                optimizer.zero_grad()
                out = model(x)
                loss = criterion(out, y)
                loss.backward()
                optimizer.step()
                train_loss += loss.item()
            
            avg_train_loss = train_loss / len(train_dl)
            
            # Val
            model.eval()
            val_loss = 0.0
            correct = 0
            total = 0
            with torch.no_grad():
                for x, y in val_dl:
                    x, y = x.to(device), y.to(device)
                    out = model(x)
                    loss = criterion(out, y)
                    val_loss += loss.item()
                    
                    _, predicted = torch.max(out.data, 1)
                    total += y.size(0)
                    correct += (predicted == y).sum().item()
            
            avg_val_loss = val_loss / len(val_dl)
            acc = 100 * correct / total
            
            print(f"Epoch {epoch}: Train Loss={avg_train_loss:.4f}, Val Loss={avg_val_loss:.4f}, Acc={acc:.2f}%")
            writer.writerow([epoch, avg_train_loss, avg_val_loss, acc])

    print(f"Training complete. Metrics saved to {csv_path}")

if __name__ == "__main__":
    train()
""")
        print(f"Created {train_path}")

    return 0

if __name__ == "__main__":
    sys.exit(main())
