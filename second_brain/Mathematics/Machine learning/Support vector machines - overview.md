---
type: concept
level: 2-core
subject: Machine learning
source: mathematical_concepts/ML_support_vector_machines.py
part_of: "[[Support vector machines]]"
tags: [math/machine-learning, level/2-core]
---
# Support vector machines: overview

Part 1 of [[Support vector machines]] · Map: [[Machine learning (map)]]


*Support Vector Machines (SVM)*

## 1. Introduction

Support Vector Machines (SVM) are supervised machine learning algorithms used for classification and regression tasks. They are particularly effective for high-dimensional data and problems where the goal is to find a clear boundary between different classes.

SVM works by finding the *optimal hyperplane* that best separates the data points of different classes. This hyperplane is chosen such that the *margin* (the distance between the nearest data points of each class and the hyperplane) is maximized.

---

## 2. Core Concept

The key idea in SVM is to represent data points as vectors in an $n$-dimensional space (where $n$ is the number of features), and then find the hyperplane that best divides the dataset into different classes.

- For a 2D dataset, the hyperplane is a line.
- For a 3D dataset, it becomes a plane.
- In higher dimensions, it's called a hyperplane.

The data points that are closest to the hyperplane and influence its position and orientation are called **support vectors**.

Mathematically, for a linear SVM, the decision boundary is defined as:

$$w \cdot x + b = 0$$

where

- $w$ is the weight vector (normal to the hyperplane),
- $x$ is the feature vector, and
- $b$ is the bias term.

A point is classified using the sign of $(w \cdot x + b)$.

---

## 3. Prerequisites to Learn SVM

Before studying SVM, it helps to understand the following:

- **Linear Algebra:** Concepts like vectors, dot products, and hyperplanes.
- **Calculus:** Gradients and optimization.
- **Probability & Statistics:** For understanding kernels and regularization.
- **Machine Learning Basics:** Concepts like supervised learning, overfitting, and cross-validation.
- **Optional but useful:** Understanding of convex optimization (since SVMs use optimization to find the optimal hyperplane).

## 4. Types of SVM

1. **Linear SVM:** Used when the data is linearly separable. Example: Separating two classes with a straight line in 2D space.
2. **Non-Linear SVM:** Used when data cannot be separated by a straight line. In this case, SVM uses kernel functions to map the data into higher dimensions where a linear separator can be found.

   Common kernel functions:
   - Linear Kernel
   - Polynomial Kernel
   - Radial Basis Function (RBF) Kernel
   - Sigmoid Kernel

---

## 5. Example

**Linear Example:** Suppose you have two features: exam score and project score. You want to classify whether a student will pass or fail. If the data points (students) can be separated by a straight line, SVM finds that line with the largest margin between pass and fail examples.

**Non-linear Example:** In a case like classifying circular data (e.g., inner circle = class A, outer ring = class B), SVM with an RBF kernel maps the data into higher-dimensional space where it becomes linearly separable.

## 6. Approach of SVM

Step-by-step process:

1. **Input data:** Training data with features and labels.
2. **Choose kernel:** Depending on whether data is linearly separable or not.
3. **Train SVM:** Find the optimal hyperplane that maximizes the margin between classes.
4. **Regularization:** Control the trade-off between maximizing margin and minimizing classification error (using the parameter $C$).
5. **Predict:** Use the trained model to classify new data points.

---

## 7. Applications of SVM

- **Text Classification:** Spam detection, sentiment analysis.
- **Image Classification:** Face recognition, handwriting detection.
- **Bioinformatics:** Cancer classification using gene expression data.
- **Finance:** Credit scoring, stock market prediction.
- **Anomaly Detection:** Identifying outliers in security or industrial systems.

---

## 8. Advantages and Disadvantages

| Advantages | Disadvantages |
|---|---|
| Works well with high-dimensional data. | Not suitable for very large datasets (training is computationally expensive). |
| Effective when there is a clear margin of separation. | Hard to choose the right kernel. |
| Memory efficient since only support vectors are used in the decision function. | Performance drops when data is heavily noisy or overlapping. |

---

## 9. Summary

Support Vector Machines are powerful classification and regression models that aim to find the best separating hyperplane between data classes. They rely on geometric intuition, optimization, and kernel tricks to handle both linear and non-linear problems effectively.

**Simple Example in Python:**

```python
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Load data
X, y = datasets.load_iris(return_X_y=True)

# Split data
X_train, X_test, y_train, y_test = (
    train_test_split(X, y, test_size=0.3, random_state=42))

# Train SVM with RBF kernel
model = SVC(kernel='rbf', C=1.0, gamma='scale')
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
```

This example trains an SVM on the Iris dataset and evaluates its accuracy.

---

> **In short:** SVM finds the optimal separating hyperplane with the largest margin, works in both linear and non-linear spaces (thanks to kernels), and is widely used in classification tasks across industries.

[[Linear SVM derivation]] →

## Topics

[[Behaviour classification]] · [[Hyperplane]] · [[Kernels and SVM]]
