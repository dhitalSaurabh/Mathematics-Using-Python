import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.preprocessing import LabelEncoder

data = [
    ["Sunny", "Hot", "High", "Weak", "No"],
    ["Sunny", "Hot", "High", "Strong", "No"],
    ["Overcast", "Hot", "High", "Weak", "Yes"],
    ["Rain", "Mild", "High", "Weak", "Yes"],
    ["Rain", "Cool", "Normal", "Weak", "Yes"],
    ["Rain", "Cool", "Normal", "Strong", "No"],
    ["Overcast", "Cool", "Normal", "Strong", "Yes"],
    ["Sunny", "Mild", "High", "Weak", "No"],
    ["Sunny", "Cool", "Normal", "Weak", "Yes"],
    ["Rain", "Mild", "Normal", "Weak", "Yes"],
    ["Sunny", "Mild", "Normal", "Strong", "Yes"],
    ["Overcast", "Mild", "High", "Strong", "Yes"],
    ["Overcast", "Hot", "Normal", "Weak", "Yes"],
    ["Rain", "Mild", "High", "Strong", "No"]
]
cols = ["Outlook", "Temperature", "Humidity", "Wind", "PlayTennis"]
df = pd.DataFrame(data, columns=cols)

encoders = {c: LabelEncoder().fit(df[c]) for c in cols}
encoded = df.apply(lambda col: encoders[col.name].transform(col))

X, y = encoded.drop("PlayTennis", axis=1), encoded["PlayTennis"]
clf = DecisionTreeClassifier(criterion="entropy", random_state=42).fit(X, y)

print(export_text(clf, feature_names=list(X.columns)))

sample = pd.DataFrame([[encoders[c].transform([v])[0] for c, v in
                        zip(X.columns, ["Sunny", "Cool", "High", "Weak"])]], columns=X.columns)
print("Prediction:", encoders["PlayTennis"].inverse_transform(clf.predict(sample))[0])