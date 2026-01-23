# Import Required Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler
from imblearn.combine import SMOTETomek


# Load Dataset
df = pd.read_csv("Heart_Disease_Prediction.csv")


# Basic Data Exploration
df.shape
df.info()
df.columns
df.dtypes
df.head()
df.tail()
df.nunique()


# Remove Duplicate Records
df = df.drop_duplicates()


# Handle Missing Values
df.isnull().sum()

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].fillna(df[col].mode()[0])
    else:
        df[col] = df[col].fillna(df[col].median())


# Label Encoding
categorical_cols = df.select_dtypes(include="object").columns

for col in categorical_cols:
    df[col] = LabelEncoder().fit_transform(df[col])

df['Heart Disease'] = LabelEncoder().fit_transform(df['Heart Disease'])


# Feature Scaling
columns_to_scale = ['Age', 'BP', 'Cholesterol', 'Max HR', 'ST depression']
scaler = StandardScaler()
df[columns_to_scale] = scaler.fit_transform(df[columns_to_scale])


# Correlation Matrix
correlation_matrix = df.corr()

plt.figure(figsize=(30, 15))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Matrix')
plt.xticks(rotation=30, ha='right')
plt.show()


# Drop Unnecessary Features
df.drop(columns=['Age'], inplace=True)


# Outlier Removal (IQR Method)
plt.figure(figsize=(6, 4))
sns.boxplot(x=df['Cholesterol'])
plt.show()

Q1 = df['Cholesterol'].quantile(0.25)
Q3 = df['Cholesterol'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df = df[(df['Cholesterol'] >= lower_bound) & (df['Cholesterol'] <= upper_bound)]

plt.figure(figsize=(6, 4))
sns.boxplot(x=df['Cholesterol'])
plt.show()


# Handle Class Imbalance
x = df.drop(columns=['Heart Disease'])
y = df['Heart Disease']

balance = SMOTETomek(random_state=42)
x, y = balance.fit_resample(x, y)


# Save Processed Dataset
df = pd.concat([x, y], axis=1)
df.to_csv('Updated.csv', index=False)