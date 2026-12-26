# Mean-Variance-Standard Deviation Calculator

freeCodeCamp **Data Analysis with Python** Certification — Project 1.

## Description

Create a function named `calculate()` in `mean_var_std.py` that uses NumPy to output the mean, variance, standard deviation, max, min, and sum of the rows, columns, and elements in a 3×3 matrix.

The input of the function should be a list containing 9 digits. The function converts the list into a 3×3 NumPy array and returns a dictionary containing the mean, variance, standard deviation, max, min, and sum along both axes and for the flattened matrix.

If a list containing less than 9 elements is passed into the function, it raises a `ValueError` exception with the message: `"List must contain nine numbers."` All returned values are plain Python lists, not NumPy arrays.

## Run

```bash
pip install -r requirements.txt
python main.py
```

`main.py` prints the result for `calculate([0,1,2,3,4,5,6,7,8])` and runs the unit tests in `test_module.py` automatically.
