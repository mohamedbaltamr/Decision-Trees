import numpy as np
X_text = [
    ["Sunny", "Hot", "High", "Weak"],
    ["Sunny", "Hot", "High", "Strong"],
    ["Overcast", "Hot", "High", "Weak"],
    ["Rain", "Mild", "High", "Weak"],
    ["Rain", "Cool", "Normal", "Weak"],
    ["Rain", "Cool", "Normal", "Strong"]
]

y = [0, 0, 1, 1, 1, 0]

X_test_text = [["Overcast", "Cool", "Normal", "Strong"]]

m = len(y)
no = y.count(0)
yes = n = y.count(1)

Hs = -1 * (((no/m) * np.log2(no/m)) + ((yes/m) * np.log2(yes/m)))
print(Hs)

#Overcast Rain

no_over_high =  X_text.count(0)