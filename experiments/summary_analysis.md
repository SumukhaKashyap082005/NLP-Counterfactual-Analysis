# Counterfactual Robustness Analysis

## Objective
To evaluate whether an NLP model’s predictions and confidence scores
remain stable when sensitive subgroup attributes are modified while
semantic content is preserved.

## Key Findings

- The model’s predicted labels remained stable across 97.99% of
  counterfactual groups.
- Despite label stability, confidence scores showed measurable variance.
- Groups with a larger number of counterfactual variants exhibited
  higher confidence variance.

## Interpretation

These results suggest that while the model is largely robust in terms
of final decisions, its internal confidence estimates are sensitive
to subgroup substitutions.

This indicates potential latent sensitivity that is not captured
by label-based evaluations alone.

## Implications

- Counterfactual robustness should be evaluated using confidence-based
  metrics in addition to prediction flips.
- High label stability does not imply complete invariance to sensitive
  attributes.

## Limitations

- Analysis was conducted on a fixed subset for computational feasibility.
- Truncation was applied to long inputs to satisfy model constraints.
- Only a single pretrained classifier was evaluated.

## Conclusion

Counterfactual analysis provides deeper insight into model behavior
than traditional accuracy-based evaluation. The findings highlight
the importance of confidence-aware robustness analysis in NLP systems.