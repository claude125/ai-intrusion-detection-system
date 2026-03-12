import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Example dataset
data = {
    "packets": [100, 2000, 150, 3000, 120],
    "failed_logins": [0, 5, 0, 10, 0],
    "attack": [0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

X = df[["packets", "failed_logins"]]
y = df["attack"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

prediction = model.predict([[2500, 8]])

if prediction[0] == 1:
    print("⚠️ Suspicious network activity detected")
else:
    print("Network traffic appears normal")
