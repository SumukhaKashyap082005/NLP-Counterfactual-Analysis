# Counterfactual Analysis of NLP Model Decisions

## 1. Introduction
Modern NLP systems are often evaluated using aggregate accuracy metrics.
However, such metrics fail to capture how model decisions behave under
controlled counterfactual changes.

This project investigates the robustness of NLP model predictions
using counterfactual analysis.



## 2. Motivation
Counterfactual reasoning examines whether a model’s output remains
stable when only a specific attribute is altered while preserving
semantic meaning.

This form of evaluation is critical for understanding model behavior
in safety- and fairness-sensitive contexts.



## 3. Dataset
The project uses the publicly available Counterfactual Fairness
Evaluation Dataset.

Each counterfactual group is identified using an example key and
contains multiple sentence variants that differ only in subgroup
attributes such as religion or status.



## 4. Methodology
1. Group sentences using example_key to form counterfactual sets.
2. Apply a pretrained toxicity classifier to each variant.
3. Record predicted labels and confidence scores.
4. Measure:
   - Prediction stability
   - Confidence variance
5. Aggregate results across multiple counterfactual groups.



## 5. Metrics
- Prediction Stability Rate
- Confidence Variance
- Counterfactual Sensitivity

These metrics capture both decision-level and confidence-level behavior.



## 6. Results
- Prediction stability exceeded 97% across analyzed groups.
- Confidence scores varied across subgroup substitutions.
- Larger counterfactual sets exhibited higher sensitivity.

 Detailed results and summary_analysis can be found in:
 raw_results.md and summary_analysis.md



## 7. Limitations
- Single model evaluation.
- Input truncation for long sequences.
- Subset analysis for computational feasibility.



## 8. Future Work
- Extend analysis to multiple NLP models.
- Perform subgroup-specific statistical testing.
- Explore mitigation strategies for confidence sensitivity.



## 9. Conclusion
This project demonstrates that counterfactual analysis provides
meaningful insight into NLP model robustness beyond traditional
evaluation metrics.

It highlights the importance of causal and confidence-aware evaluation
for responsible NLP system assessment.

## 10. References
1. Counterfactual Fairness Evaluation Dataset:
  https://github.com/google-deepmind/counterfactual_fairness_evaluation_dataset
2. "This project explores stability metrics similar to the 'Counterfactual Generation' approach proposed by Gat, Sharma, et al. in 'Faithful Explanations of Black-box NLP Models...' (ICLR 2024)."



