from sklearn.linear_model import LinearRegression
import numpy as np

def predict_crowd(history):

    X = np.arange(len(history)).reshape(-1, 1)
    y = np.array(history)

    model = LinearRegression()
    model.fit(X, y)

    next_time = np.array([[len(history)]])
    prediction = model.predict(next_time)[0]

    prediction = max(0, min(100, prediction))

    if prediction >= 80:
        status = "CRITICAL"
    elif prediction >= 60:
        status = "WATCH"
    else:
        status = "NORMAL"

    return round(prediction, 2), status


# Example crowd history
history = [40, 45, 55, 65, 75]

result, status = predict_crowd(history)

print("Predicted Crowd Density:", result, "%")
print("Crowd Status:", status)
