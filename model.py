import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
import joblib

df = pd.read_csv('house_data.csv')

X = df[['Area', 'Bedrooms', 'Location']]
y = df['Price']

column_trans = ColumnTransformer(
    transformers=[('loc', OneHotEncoder(), ['Location'])],
    remainder='passthrough'
)

X_encoded = column_trans.fit_transform(X)

model = LinearRegression()
model.fit(X_encoded, y)

joblib.dump((model, column_trans), 'house_model.pkl')
print("Model trained and saved with location-based pricing.")
