# Simple Machine Learning Example

## Project Overview

This project demonstrates a simple example of machine learning using Python and the `scikit-learn` library.

The model uses **Linear Regression** to learn the relationship between the number of hours a student studies and their exam mark.

The project demonstrates the basic machine learning process:

- Preparing data
- Splitting data into training and testing sets
- Creating a machine learning model
- Training the model
- Making predictions
- Evaluating the model

The purpose of this project is to demonstrate a simple machine learning example that is easy to understand and explain.

## Technologies Used

- Python 3.14
- scikit-learn 1.9.0
- Visual Studio Code
- Git and GitHub

# Setup Instructions
Follow the steps below to run the project on your own computer.

## 1. Clone the Repository
Open a terminal or PowerShell window and run:

```bash
git clone https://github.com/Keamo-Molefane/Machine_Learning.git
```
Then move into the project folder:

```bash
cd Machine_Learning
```

## 2. Check Python
Check that Python is installed:
```bash
python --version
```
The project was developed using Python 3.14.

## 3. Create and Activate Virtual Environment
### Create a virtual environment using:
```bash
python -m venv .venv
```
The virtual environment keeps the project's packages separate from other Python projects.
### Activate environment:
#### Windows PowerShell
```powershell
.venv\Scripts\activate
```
#### macOS/Linux
```bash
source .venv/bin/activate
```
After activation, `(.venv)` should appear at the beginning of the terminal.

## 5. Install the Required Packages
Install the packages listed in `requirements.txt`

## 6. Run the Program
Run the Python program using:
```bash
python simple_ml.py
```
---
The program will:

1. Load the example data.
2. Split the data into training and testing data.
3. Create a Linear Regression model.
4. Train the model.
5. Make predictions.
6. Calculate the Mean Absolute Error.
7. Display the results.

# How the Machine Learning Works

## 1. Importing the Libraries
The program starts by importing three tools from scikit-learn:
```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
```
### `train_test_split`
This function divides the data into training data and testing data.

### `LinearRegression`
This is the machine learning algorithm used to learn the relationship between study hours and exam marks.

### `mean_absolute_error`
This is used to measure how close the model's predictions are to the actual values.

## 2. Preparing the Data
The program uses the following data:
```python
hours = [[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]]
marks = [48, 54, 61, 63, 72, 74, 81, 85, 87, 94]
```
The `hours` variable represents the number of hours studied.
The `marks` variable represents the corresponding exam marks.

The number of hours studied is the **feature** or input.
The exam mark is the **target** or output.

Variables for project:
```text
X = features/input = hours
y = target/output = marks
```
## 3. Splitting the Data
The data is split using:
```python
X_train, X_test, y_train, y_test = train_test_split(
    hours,
    marks,
    test_size=0.2,
    random_state=42 ## since `train_test_split()` randomly selects data, 'random_state = 42', makes the split reproducible.
)
```
The data is divided into:
- 80% training data
- 20% testing data

The training data is used to teach the model.
The testing data is used to check whether the model can make predictions using data that it did not see during training.

The four variables represent:
| Variable | Description |
|---|---|
| `X_train` | Input values used for training |
| `X_test` | Input values used for testing |
| `y_train` | Actual training results |
| `y_test` | Actual testing results |

## 5. Creating the Model
The Linear Regression model is created using:
```python
model = LinearRegression()
```
At this point, the model has not learned anything yet, it is simply an empty machine learning model that is ready to be trained.

## 6. Training the Model
The model is trained using:
```python
model.fit(X_train, y_train)
```
The `fit()` method is where the model learns from the training data.

It receives:
```text
X_train → input data
y_train → correct answers
```
The model analyses the training examples and learns the mathematical relationship between hours studied and exam marks.

## 7. Making Predictions
Once the model has been trained, it can make predictions using:
```python
predictions = model.predict(X_test)
```
The `predict()` method uses the relationship learned during training to estimate the marks for the testing data.

# 8. Evaluating the Model
The model is evaluated using Mean Absolute Error:
```python
mae = mean_absolute_error(y_test, predictions)
```
MAE stands for **Mean Absolute Error**.
It measures the average difference between the actual values and the predicted values.
A lower MAE generally means that the predictions are closer to the actual values.

# Conclusion
This project demonstrates a basic machine learning workflow using Python and scikit-learn.
A Linear Regression model was trained using data representing the relationship between hours studied and exam marks.
The model was then used to predict marks for testing data that it had not seen during training.

The project demonstrates:
- Features and targets
- Training and testing data
- Linear Regression
- Model training using `fit()`
- Predictions using `predict()`
- Model evaluation using Mean Absolute Error

The model produced a Mean Absolute Error of approximately:
```text
1.75
```
This means that the model's predictions were approximately 1.75 marks away from the actual marks on average for the selected test data.
This project provides a basic foundation for understanding how machine learning models learn relationships from data and use those relationships to make predictions.
