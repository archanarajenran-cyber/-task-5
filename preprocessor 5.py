# Task 5 - Decision Tree & Random Forest on Heart Disease Dataset

# 📚 Import libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# 📂 Load dataset
data = pd.read_csv("heart.csv")

# 🧐 Basic info
print("Dataset shape:", data.shape)
print("\nFirst 5 rows:\n", data.head())

# 🔍 Separate features and target
X = data.drop('target', axis=1)
y = data['target']

# 🧩 Split data into train-test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 🌳 Train Decision Tree Classifier
dt = DecisionTreeClassifier(random_state=42)
dt.fit(X_t_
