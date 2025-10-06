import numpy as np

data = [1,2,3,4,5,6,7,8,9,10]
mean_val = np.mean(data)
std_val = np.std(data)
variance_val = np.var(data)

print('Mean: {}'.format(mean_val))
print('Standard Deviation: {}'.format(std_val))
print('Variance: {}'.format(variance_val))