import torch
import torch.nn as nn


def train_linear_probe_torch_lbfgs(
    train_features,
    train_labels,
    device="cuda",
    weight_decay=1e-4,
    tol=1e-4,
    max_iter=1000,
    history_size=10,
    n_classes=1_000,
):
    
    feat_dim = int(train_features.shape[1])
    probe = nn.Linear(feat_dim, n_classes).to(device)
    nn.init.normal_(probe.weight, std=0.01)
    nn.init.zeros_(probe.bias)

    feats_gpu = train_features.to(
        device=device, dtype=torch.float32, non_blocking=True
    )
    labels_gpu = train_labels.to(device=device, non_blocking=True)

    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.LBFGS(
        probe.parameters(), lr=1.0,
        max_iter=max_iter,
        tolerance_grad=tol,
        tolerance_change=1e-12,
        history_size=history_size,
        line_search_fn="strong_wolfe",
    )

    def closure() -> torch.Tensor:
        optimizer.zero_grad(set_to_none=True)
        logits = probe(feats_gpu)
        loss = criterion(logits, labels_gpu)
        if weight_decay > 0.0:
            loss = loss + 0.5 * weight_decay * probe.weight.pow(2).sum()
        loss.backward()
        return loss

    optimizer.step(closure)
    
    return probe