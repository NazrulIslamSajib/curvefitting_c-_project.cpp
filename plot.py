import matplotlib.pyplot as plt

x_vals = []
y_actual = []
y_pred = []

with open("output.txt") as f:
    for line in f:
        if line.startswith("#"):
            continue
        x, y, yp = map(float, line.strip().split())
        x_vals.append(x)
        y_actual.append(y)
        y_pred.append(yp)

plt.figure(figsize=(8, 5))
plt.plot(x_vals, y_actual, 'ro', label='Actual Data')
plt.plot(x_vals, y_pred, 'b-', label='Fitted Curve')

plt.xlabel('X')
plt.ylabel('Y')
plt.title('Least Squares Fitting')
plt.legend()
plt.grid(True)
plt.show()
