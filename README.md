📈 Salary Predictor Web App

A simple Machine Learning–powered Salary Prediction web app built using Linear Regression, deployed using Streamlit and Render.

This app predicts an employee’s salary based on years of experience.
Straightforward ML project + clean UI = perfect beginner deployment.

🚀 Live Demo

👉 App Link: https://salary-predictor-az5a.onrender.com

🧠 How It Works

The model is trained on a salary dataset containing:
Years of Experience
Salary

ML model used: Linear Regression
File loaded at runtime: linearmodel.pkl

The app takes user input → runs the model → outputs predicted salary.

🗂️ Project Structure
salary-predictor/
│
├── app.py                  # Streamlit app
├── linearmodel.pkl         # Trained ML model
├── requirements.txt        # Dependencies for Render/Streamlit
├── archive/
│   └── Employees.xlsx      # Raw dataset (optional)
│
└── README.md               # You’re reading this

🛠️ Tech Stack

Python 3
Streamlit (frontend)
Scikit-learn (ML model)
Pandas, NumPy
Render (Deployment)

🌐 Deployment (Render)

Commit project to GitHub
On Render → Create Web Service

Build Command:
pip install -r requirements.txt

Start Command:
streamlit run app.py --server.port $PORT --server.address 0.0.0.0

Deploy → Get your public URL → Done.

📥 Installation (Local)
Clone the repo:
git clone https://github.com/your-username/salary-predictor.git
cd salary-predictor

Install dependencies:
pip install -r requirements.txt

Run Streamlit app:
streamlit run app.py

✨ Features
Clean Streamlit UI
Real-time salary prediction
Interactive input sliders/text fields
Deployed & accessible globally
ML model pre-loaded (fast inference)

📊 Future Improvements
Add data visualization
Add more features: education, role, city, etc.
Try Polynomial Regression or Random Forest
Add file upload prediction
Improve UI styling

🙌 Author

Built by Shubham Penkar only
