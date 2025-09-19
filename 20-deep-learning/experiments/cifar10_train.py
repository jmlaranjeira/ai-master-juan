from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torch.utils.tensorboard import SummaryWriter
from torchvision import datasets, transforms

try:
    import mlflow

    MLFLOW = True
except Exception:
    MLFLOW = False

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
RUN_DIR = Path("20-deep-learning/experiments/runs")
RUN_DIR.mkdir(parents=True, exist_ok=True)


class SmallCNN(nn.Module):
    def __init__(self, num_classes: int = 10):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(3, 32, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Flatten(),
            nn.Linear(64 * 8 * 8, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, num_classes),
        )

    def forward(self, x):
        return self.net(x)


@dataclass
class Config:
    batch_size: int = 128
    epochs: int = 5
    lr: float = 1e-3
    early_stop_patience: int = 3


def accuracy(logits, y):
    preds = logits.argmax(dim=1)
    return (preds == y).float().mean().item()


def train(cfg: Config = Config()):
    tfm = transforms.Compose(
        [
            transforms.RandomHorizontalFlip(),
            transforms.RandomCrop(32, padding=4),
            transforms.ToTensor(),
            transforms.Normalize((0.4914, 0.4822, 0.4465), (0.247, 0.243, 0.261)),
        ]
    )
    tfm_val = transforms.Compose(
        [
            transforms.ToTensor(),
            transforms.Normalize((0.4914, 0.4822, 0.4465), (0.247, 0.243, 0.261)),
        ]
    )

    tr = datasets.CIFAR10(
        root="20-deep-learning/experiments/data",
        train=True,
        transform=tfm,
        download=True,
    )
    te = datasets.CIFAR10(
        root="20-deep-learning/experiments/data",
        train=False,
        transform=tfm_val,
        download=True,
    )
    tr_dl = DataLoader(tr, batch_size=cfg.batch_size, shuffle=True, num_workers=2)
    val_dl = DataLoader(te, batch_size=cfg.batch_size, shuffle=False, num_workers=2)

    model = SmallCNN().to(DEVICE)
    opt = optim.Adam(model.parameters(), lr=cfg.lr)
    loss_fn = nn.CrossEntropyLoss()
    writer = SummaryWriter(str(RUN_DIR))

    best_acc = 0.0
    patience = 0
    if MLFLOW:
        mlflow.set_experiment("cifar10")
        mlflow.start_run()
        mlflow.log_params(
            {"batch_size": cfg.batch_size, "epochs": cfg.epochs, "lr": cfg.lr}
        )

    for epoch in range(cfg.epochs):
        model.train()
        train_loss = 0.0
        train_acc = 0.0
        for X, y in tr_dl:
            X, y = X.to(DEVICE), y.to(DEVICE)
            opt.zero_grad()
            logits = model(X)
            loss = loss_fn(logits, y)
            loss.backward()
            opt.step()
            train_loss += loss.item()
            train_acc += accuracy(logits, y)
        train_loss /= len(tr_dl)
        train_acc /= len(tr_dl)

        model.eval()
        val_loss = 0.0
        val_acc = 0.0
        with torch.inference_mode():
            for X, y in val_dl:
                X, y = X.to(DEVICE), y.to(DEVICE)
                logits = model(X)
                loss = loss_fn(logits, y)
                val_loss += loss.item()
                val_acc += accuracy(logits, y)
        val_loss /= len(val_dl)
        val_acc /= len(val_dl)

        writer.add_scalars("loss", {"train": train_loss, "val": val_loss}, epoch)
        writer.add_scalars("acc", {"train": train_acc, "val": val_acc}, epoch)
        if MLFLOW:
            mlflow.log_metrics(
                {
                    "train_loss": train_loss,
                    "val_loss": val_loss,
                    "train_acc": train_acc,
                    "val_acc": val_acc,
                },
                step=epoch,
            )

        if val_acc > best_acc:
            best_acc = val_acc
            patience = 0
            torch.save(model.state_dict(), RUN_DIR / "cifar10_best.pt")
        else:
            patience += 1
            if patience >= cfg.early_stop_patience:
                break

    if MLFLOW:
        mlflow.log_metric("best_val_acc", best_acc)
        mlflow.log_artifact(str(RUN_DIR / "cifar10_best.pt"))
        mlflow.end_run()

    print({"best_val_acc": best_acc})


if __name__ == "__main__":
    train()
