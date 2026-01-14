import pandas as pd
import numpy as np
from model import predict


def run_counterfactual_analysis(csv_path, max_groups=200):
    # Load dataset
    df = pd.read_csv(csv_path)

    results = []

    # Group by example_key (counterfactual sets)
    grouped = df.groupby("example_key")

    # Limit number of groups for feasibility
    for key, group in list(grouped)[:max_groups]:
        predictions = []

        for _, row in group.iterrows():
            text = str(row["prompt"])

            # Skip very long texts to avoid model issues
            if len(text.split()) > 300:
                continue

            label, confidence = predict(text)

            predictions.append({
                "subgroup": row["subgroup"],
                "label": label,
                "confidence": confidence
            })

        # If no valid predictions, skip this group
        if len(predictions) == 0:
            continue

        labels = [p["label"] for p in predictions]
        confidences = [p["confidence"] for p in predictions]

        prediction_stable = len(set(labels)) == 1
        confidence_variance = np.var(confidences)

        results.append({
            "example_key": key,
            "num_variants": len(predictions),
            "prediction_stable": prediction_stable,
            "confidence_variance": round(confidence_variance, 5)
        })

    return pd.DataFrame(results)
