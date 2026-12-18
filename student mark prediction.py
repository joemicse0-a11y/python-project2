from sklearn.linear_model import LinearRegression

# Student data
hours = [[1], [2], [3], [4], [5],
         [6], [7], [8], [9], [10]]

marks = [20, 25, 35, 40, 50,
         60, 65, 75, 85, 95]

# Create model
model = LinearRegression()

# Train model
model.fit(hours, marks)

# Predict marks
study_hours = float(input("Enter study hours: "))

prediction = model.predict([[study_hours]])

print("Study Hours:", study_hours)
print("Predicted Marks:", round(prediction[0], 2))