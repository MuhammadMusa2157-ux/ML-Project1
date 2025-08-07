Student Performance Prediction with Linear Regression
Project Overview
This project demonstrates the use of Linear Regression to predict a student's Total Score based on their Study Hours per Week.
It also evaluates the model's performance using common regression metrics and visualizes the relationship between study hours and scores.

📂 Dataset
The dataset used is Students_Performance_Dataset.csv, which contains:

Study_Hours_per_Week → Number of hours a student studies per week

Total_Score → The student's final score

🛠️ Technologies Used
Python 3.x

Pandas → Data loading & manipulation

Scikit-learn → Machine learning model & metrics

Matplotlib → Data visualization

NumPy → Mathematical calculations

📈Model & Workflow
Load Data → Read CSV using Pandas

Feature Selection → Study_Hours_per_Week (X) and Total_Score (y)

Model Training → Fit Linear Regression model

Predictions → Predict scores based on study hours

Evaluation →

Mean Absolute Error (MAE)

Mean Squared Error (MSE)

Root Mean Squared Error (RMSE)

R² Score

Visualization →

Regression Line Plot

Scatter Plot with prediction line

User Input Prediction → Predict score for custom study hours
📊 Example Graphs
1️⃣ Regression Line
Shows predicted trend between study hours and scores.

2️⃣ Scatter Plot with Prediction Line
Visual representation of dataset points and model predictions.

🚀 How to Run
Clone the repository

bash
Copy
Edit
git clone https://github.com/yourusername/study-hours-score-prediction.git
cd study-hours-score-prediction
Install dependencies

bash
Copy
Edit
pip install pandas scikit-learn matplotlib numpy
Run the script

bash
Copy
Edit
python study_score_prediction.py
Enter Study Hours when prompted to get predicted score.

📌 Output Example
yaml
Copy
Edit
Mean Absolute Error :  42.35
Mean Squared Error :  2135.42
Root Mean Squared Error :  46.19
R2 Score :  0.78

Enter the number of hours studied: 15
Predicted score for 15.0 hours studied: 80
📢 Notes
Ensure that Students_Performance_Dataset.csv is in the same directory as the script.
The model assumes a linear relationship between study hours and scores.

⚠ Limitations
The low R² score indicates weak correlation between study hours and scores in this dataset.

Other factors like study methods, attendance, or prior knowledge may play a bigger role.

📌 Future Improvements
Add more relevant features to improve model accuracy

Try other models (e.g., Polynomial Regression, Random Forest)

Clean and preprocess the dataset further





Ensure that Students_Performance_Dataset.csv is in the same directory as the script.

The model assumes a linear relationship between study hours and scores.
