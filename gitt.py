import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Salary":[12000,30000,50000,98000,57000,35000,20000,65000,34000,98000]
}

df =pd.DataFrame(data)
df["Age"] =[23, 25, 28, 32, 35, 40, 44, 48, 52, 58]


fig, axs = plt.subplots(1, 2,figsize=(15, 5))

axs[0].hist(df["Salary"])
axs[0].set_title("Salary Distribution")

axs[1].scatter(df["Age"], df["Salary"])
axs[1].set_title("Age vs Salary")

# plt.tight_layout()   # optional, better spacing
plt.show()           # required to display the graph
