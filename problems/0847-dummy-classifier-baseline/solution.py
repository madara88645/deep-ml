import numpy as np
from collections import Counter


def dummy_classifier(y_train, n_test, strategy, constant=None):
    predictions = []
    counts = Counter(y_train)

    if strategy == "most_frequent":
        most_frequent = max(sorted(counts), key=counts.get)

        for i in range(n_test):
            predictions.append(most_frequent)

    elif strategy == "constant":
        for i in range(n_test):
            predictions.append(constant)

    elif strategy == "uniform":
        unique_classes = sorted(set(y_train))

        for i in range(n_test):
            predictions.append(unique_classes[i % len(unique_classes)])

    elif strategy == "stratified":
        ratios = {c: counts[c] / len(y_train) for c in counts}
        quotas = {c: ratios[c] * n_test for c in counts}

        integers = {c: int(quotas[c]) for c in counts}
        fractions = {c: quotas[c] % 1 for c in counts}

        remaining = n_test - sum(integers.values())

        ranked = sorted(sorted(fractions), key=fractions.get, reverse=True)

        for i in range(remaining):
            integers[ranked[i]] += 1

        for c in sorted(integers):
            predictions.extend([c] * integers[c])

    return predictions
