# Iris Flower Classification

A machine learning classification project that predicts the species of an Iris flower—**Setosa**, **Versicolor**, or **Virginica**—based on its sepal and petal measurements.

## Flower Classes

| *Iris setosa* | *Iris versicolor* | *Iris virginica* |
| :---: | :---: | :---: |
| ![Iris setosa](Setsosa.jpg) | ![Iris versicolor](Versicolor.jpg) | ![Iris virginica](Virginica.jpg) |

*(Make sure the image files are placed in the same folder as your `README.md`, or update the paths above if you put them in an `images/` folder.)*

## Dataset

The dataset contains **151 samples** split into training and testing sets:

* **Training set:** 121 samples (~80%)
* **Test set:** 30 samples (~20%)
* **Features:** Sepal length, Sepal width, Petal length, Petal width
* **Target classes:** `Setosa`, `Versicolor`, `Virginica`

## Model

This project uses **Linear Regression** *(Note: double-check if you meant Logistic Regression!)* to classify the three Iris species.

* **Accuracy:** `[Add your test accuracy here, e.g., 96.7%]`

## Getting Started

### Prerequisites
Make sure you have Python installed along with the required libraries:
```bash
pip install numpy pandas scikit-learn
