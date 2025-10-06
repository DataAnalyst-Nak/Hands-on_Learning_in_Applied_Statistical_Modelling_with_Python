import scipy.stats as st

die = st.randint(1,7)
probab = st.distributions.binom(6,1).pmf(6)

print(f'Probability of rolling a 6: {probab}')