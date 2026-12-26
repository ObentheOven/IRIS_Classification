# Iris Flower Classification

A machine learning classification project with a Tkinter desktop GUI that predicts the species of an Iris flower—**Setosa**, **Versicolor**, or **Virginica**—from sepal and petal measurements.

## Flower Classes

| *Iris setosa* | *Iris versicolor* | *Iris virginica* |
| :---: | :---: | :---: |
| ![Iris setosa](Setsosa.jpg) | ![Iris versicolor](Versicolor.jpg) | ![Iris virginica](Virginica.jpg) |

## Dataset

* **Source:** `iris_dataset.xlsx`
* **Shape:** 150 rows × 5 columns (`SepalLengthCm`, `SepalWidthCm`, `PetalLengthCm`, `PetalWidthCm`, `Species`)
* **Split:** 121 training samples / 30 test samples
* **Target classes:** `setosa`, `versicolor`, `virginica`

### Sample Rows

| Index | SepalLengthCm | SepalWidthCm | PetalLengthCm | PetalWidthCm | Species |
| :---: | :---: | :---: | :---: | :---: | :--- |
| 0 | 5.1 | 3.5 | 1.4 | 0.2 | setosa |
| 1 | 4.9 | 3.0 | 1.4 | 0.2 | setosa |
| 2 | 4.7 | 3.2 | 1.3 | 0.2 | setosa |
| 3 | 4.6 | 3.1 | 1.5 | 0.2 | setosa |
| 4 | 5.0 | 3.6 | 1.4 | 0.2 | setosa |
| ... | ... | ... | ... | ... | ... |
| 145 | 6.7 | 3.0 | 5.2 | 2.3 | virginica |
| 146 | 6.3 | 2.5 | 5.0 | 1.9 | virginica |
| 147 | 6.5 | 3.0 | 5.2 | 2.0 | virginica |
| 148 | 6.2 | 3.4 | 5.4 | 2.3 | virginica |
| 149 | 5.9 | 3.0 | 5.1 | 1.8 | virginica |

## Model & Evaluation

* **Model:** `LogisticRegression` (default parameters; multi-class classification)
* **Test Accuracy:** **0.93** (93.33% — 28 / 30 correct)
* **Macro Avg:** Precision `0.94`, Recall `0.94`, F1-score `0.94`
* **Weighted Avg:** Precision `0.94`, Recall `0.93`, F1-score `0.93`

| Confusion Matrix | Desktop GUI Preview |
| :---: | :---: |
| ![Confusion Matrix](<img width="497" height="661" alt="Result" src="https://github.com/user-attachments/assets/746ec9e1-4660-4d6a-90cd-f13cdee6272f" />
) | ![Tkinter GUI](<img width="511" height="418" alt="Matrix" src="https://github.com/user-attachments/assets/ff5e5515-b711-4abc-8f5e-7404abf58b86" />
) |

### Classification Report

```text
              precision    recall  f1-score   support

      setosa       1.00      1.00      1.00         8
  versicolor       1.00      0.83      0.91        12
   virginica       0.83      1.00      0.91        10

    accuracy                           0.93        30
   macro avg       0.94      0.94      0.94        30
weighted avg       0.94      0.93      0.93        30
