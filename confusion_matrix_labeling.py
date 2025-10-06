import matplotlib.pyplot as plt
import seaborn as sns

# Example confusion matrix
#        Predicted
#        No   Yes
# Actual
# No    TN   FP
# Yes   FN   TP
conf_matrix = [[90, 10],
               [15, 85]]

labels = ["No", "Yes"]  # Class labels
annot_text = [["TN", "FP"],
              ["FN", "TP"]]

plt.figure(figsize=(4, 3))
ax = sns.heatmap(conf_matrix, annot=True, fmt="d", cmap="Blues",
                 xticklabels=labels, yticklabels=labels,
                 linecolor="#005b7e", linewidths=3,
                 cbar=False, square=True)

# Add the TP/FP/FN/TN annotations
for i in range(2):
    for j in range(2):
        ax.text(j + 0.5, i + 0.2, annot_text[i][j],
                ha="center", va="center", color="black", fontsize=10)

plt.title("LOGISTIC REGRESSION CONFUSION MATRIX", fontsize=14)
plt.xlabel("Predicted", fontsize=12)
plt.ylabel("Actual", fontsize=12)
plt.tight_layout()
plt.show()
