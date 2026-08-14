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
