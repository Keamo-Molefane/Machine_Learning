#!/usr/bin/env python3

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error


def main():
    # Data: hours studied and corresponding exam marks
    hours = [[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]]
    marks = [48, 54, 61, 63, 72, 74, 81, 85, 87, 94]

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        hours,
        marks,
        test_size=0.2,
        random_state=42
    )

    # Create the linear regression model
    model = LinearRegression()

    # Train the model
    model.fit(X_train, y_train)

    # Make predictions using the testing data
    predictions = model.predict(X_test)

    # Calculate the Mean Absolute Error
    mae = mean_absolute_error(y_test, predictions)

    # Display the results
    print("Testing hours:", X_test)
    print("Actual marks:", y_test)
    print("Predicted marks:", predictions.round(2))
    print("Mean Absolute Error:", round(mae, 2))


if __name__ == "__main__":
    main()
