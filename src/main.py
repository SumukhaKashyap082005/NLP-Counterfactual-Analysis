from counterfactual_analysis import run_counterfactual_analysis

results = run_counterfactual_analysis(
    "../data/counterfactual_fairness_dataset_expanded.csv",
    max_groups=200
)

print(results.head())

print("\nSummary:")
print("Total groups analyzed:", len(results))
print("Prediction stable %:", results["prediction_stable"].mean())
print("Average confidence variance:", results["confidence_variance"].mean())
