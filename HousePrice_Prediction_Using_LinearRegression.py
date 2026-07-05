# import kagglehub
# # Download latest version
# train. = kagglehub.competition_download('house-prices-advanced-regression-techniques')
# print("Path to competition files:", path)

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error
# from sklearn.metrics import mean_squared_error
# from sklearn.metrics import r2_score

# df = pd.read_csv("train.csv")

# features = [
#     'OverallQual',
#     'GrLivArea',
#     'BedroomAbvGr',
#     'FullBath',
#     'GarageCars'
# ]

# X = df[features]
# y = df['SalePrice']

# X = X.fillna(X.mean())

# X_train, X_test, y_train, y_test = train_test_split(
#     X,
#     y,
#     test_size=0.2,
#     random_state=42
# )

# model = LinearRegression()

# model.fit(X_train, y_train)

# y_pred = model.predict(X_test)

# print("R² Score:", r2_score(y_test, y_pred))
# print("MAE:", mean_absolute_error(y_test, y_pred))

# plt.figure(figsize=(8,6))
# plt.scatter(y_test, y_pred)
# plt.xlabel("Actual Price")
# plt.ylabel("Predicted Price")
# plt.title("Actual vs Predicted House Price")
# plt.show()

# plt.figure(figsize=(10,8))
# sns.heatmap(
#     df[features + ['SalePrice']].corr(),
#     annot=True,
#     cmap='coolwarm'
# )
# plt.title("Correlation Heatmap")
# plt.show()



#--------------------------------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load Dataset
df = pd.read_csv("Housing.csv")

# Convert categorical columns into numerical values
df = pd.get_dummies(df, drop_first=True)

# Features and Target
X = df.drop('price', axis=1)
y = df['price']

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model Training
model = LinearRegression()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
print("Model Performance")
print("-" * 30)
print("R² Score:", r2_score(y_test, y_pred))
print("MAE:", mean_absolute_error(y_test, y_pred))
print("MSE:", mean_squared_error(y_test, y_pred))
print("RMSE:", np.sqrt(mean_squared_error(y_test, y_pred)))

# Actual vs Predicted Plot
plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred)

plt.xlabel("Actual House Price")
plt.ylabel("Predicted House Price")
plt.title("Actual vs Predicted House Prices")

plt.show()

# Correlation Heatmap
plt.figure(figsize=(12, 8))

sns.heatmap(
    df.corr(),
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")

plt.show()