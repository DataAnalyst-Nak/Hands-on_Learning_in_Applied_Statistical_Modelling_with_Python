
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = np.random.uniform(low=0, high=1, size=1000)
sns.histplot(data, kde=True)
plt.title("Uniform Distribution")
plt.show()
