import matplotlib.pyplot as plt
import pandas as pd

A = pd.read_csv('simple.csv')
b=A
# maan lo CSV me 2 column hain: x aur y
plt.plot(b,A)

plt.show()