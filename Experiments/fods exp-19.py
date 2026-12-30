
import numpy as np
from scipy import stats

# Sample data
drug = np.array([
    12, 15, 10, 14, 13, 16, 11, 15, 12, 14,
    13, 17, 10, 12, 15, 14, 11, 13, 16, 12,
    14, 15, 13, 11, 12
])

placebo = np.array([
    5, 7, 4, 6, 5, 8, 3, 6, 4, 7,
    5, 6, 4, 5, 7, 3, 6, 5, 4, 8,
    5, 6, 4, 7, 5
])

# Calculate confidence interval
drug_ci = stats.t.interval(
    0.95, df=len(drug)-1,
    loc=np.mean(drug),
    scale=stats.sem(drug)
)

placebo_ci = stats.t.interval(
    0.95, df=len(placebo)-1,
    loc=np.mean(placebo),
    scale=stats.sem(placebo)
)

# Display results
print("Drug Group")
print("Mean:", np.mean(drug))
print("95% Confidence Interval:", drug_ci)

print("\nPlacebo Group")
print("Mean:", np.mean(placebo))
print("95% Confidence Interval:", placebo_ci)

