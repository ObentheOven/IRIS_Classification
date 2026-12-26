# Iris Flower Classification

A machine learning classification project with a Tkinter desktop GUI that predicts the species of an Iris flower—**Setosa**, **Versicolor**, or **Virginica**—from sepal and petal measurements.

## Flower Classes

| *Iris setosa* | *Iris versicolor* | *Iris virginica* |
| :---: | :---: | :---: |
| ![Iris setosa](Setsosa.jpg) | ![Iris versicolor](Versicolor.jpg) | ![Iris virginica](Virginica.jpg) |

## Dataset

* **Source:** `iris_dataset.xlsx`
* **Split:** 121 training samples / 30 test samples (151 total)
* **Features:** `SepalLengthCm`, `SepalWidthCm`, `PetalLengthCm`, `PetalWidthCm`
* **Target classes:** `Setosa`, `Versicolor`, `Virginica`

## Model & Evaluation

* **Model:** `LogisticRegression` (multi-class classification)
* **Test Accuracy:** **93.33%** (28 / 30 correct based on the confusion matrix below)
* **Evaluation metrics:** Confusion matrix (`confusion_matrix`) and classification report (`classification_report`)

| Confusion Matrix | Desktop GUI Preview |
| :---: | :---: |
| ![Confusion Matrix](1000069287.jpg) | ![Tkinter GUI](1000069288.jpg) |

## Technologies & Libraries

* **Python** (with built-in `tkinter` for the GUI)
* **pandas** (`pd`) — data loading and manipulation
* **NumPy** (`np`) — numerical operations
* **scikit-learn** — `train_test_split`, `LogisticRegression`, `classification_report`, `confusion_matrix`
* **seaborn** (`sns`) — plotting/visualizations
* **openpyxl** — reading `.xlsx` Excel files with pandas

## Getting Started

### Prerequisites

```bash
pip install numpy pandas scikit-learn seaborn openpyxl
