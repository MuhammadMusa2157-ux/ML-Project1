import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error, r2_score

import matplotlib.pyplot as plt
import numpy as np

data=pd.read_csv("Students_Performance_Dataset.csv")
#input and output
X=data[['Study_Hours_per_Week']]
y=data['Total_Score']

#train the model
model = LinearRegression()
model.fit(X,y)
model_predicated=model.predict(X)


mae = mean_squared_error(data['Study_Hours_per_Week'], data['Total_Score'])
mse=mean_squared_error(data['Study_Hours_per_Week'],data['Total_Score'])
r2=r2_score(data['Study_Hours_per_Week'],data['Total_Score'])
rmse=np.sqrt(mse)
print("Mean Absolute Error : ",round(mae,2))
print("Mean Squared Error : ",round(mse ,2))
print("Root Mean Squared Error : ",round(rmse,2))
print("R2 Score : ",r2)

plt.figure(figsize=(10, 6))
plt.plot(data['Study_Hours_per_Week'], model_predicated, color='red', label='Predicted Line')
plt.title('Study Hours vs Total Score')
plt.xlabel('Study Hours per Week')
plt.ylabel('Total Score')
plt.legend()
plt.grid()
plt.show()


#create a scatter plt
plt.figure(figsize=(10, 6))
plt.scatter(data['Study_Hours_per_Week'], data['Total_Score'], color='blue', alpha=0.5, label='Data Points')
plt.plot(data['Study_Hours_per_Week'], model_predicated, color='red', label='Predicted Line')
plt.title('Study Hours vs Total Score')         
plt.xlabel('Study Hours per Week')
plt.ylabel('Total Score')
plt.legend()
plt.grid()
plt.show()




try:
    predicted_hours = float(input("Enter the number of hours studied: "))
    predicted_scores=model.predict([[predicted_hours]])
    print(f"Predicted score for {predicted_hours} hours studied: {round(predicted_scores[0])}")
except ValueError:
    print("Please enter a valid number for hours studied.")