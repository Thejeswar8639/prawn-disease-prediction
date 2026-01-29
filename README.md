Aqua Prawn Disease Prediction System

An AI-powered full-stack web application for aquaculture farmers to detect prawn diseases, get instant advisory support, and manage farm health using modern web technologies and machine learning architecture.

📌 Project Overview

Aqua Prawn Health Dashboard is designed to help aquaculture farmers:

Detect prawn diseases using image-based prediction (CNN-ready)

Get expert AI guidance on pond management and disease treatment

Use a simple dashboard with role-based login (Farmer/Admin)

Access advisory tools for better farming decisions

This project combines Frontend + Backend + AI API integration, making it a strong real-world portfolio project.

🚀 Features
👨‍🌾 Farmer Features

Disease prediction (image upload)

AI aquaculture expert chatbot

Dashboard with interactive cards

Login / Register system

Secure session handling

👨‍💼 Admin Features

Role-based dashboard

AI assistant access

User management (structure ready)

🤖 AI Assistant

Uses Gemini API

Acts as aquaculture expert

Multilingual replies

Gives concise, actionable bullet-point advice

🛠️ Tech Stack

Frontend:

HTML

CSS (Modern Glass UI Design)

JavaScript

Backend:

Python

Flask

Flask-CORS

REST APIs

AI Integration:

Google Gemini API (google.genai)

ML Ready:

CNN integration ready using .h5 model

Architecture supports TensorFlow/Keras model loading

Tools:

Git & GitHub

VS Code

Postman (API testing)

📂 Project Structure
Prawn disease predictor/
│
├── backend/
│   ├── app.py
│   ├── auth.py
│   ├── uploads/
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── predict.html
│   ├── expert.html
│   ├── css/style.css
│   └── js/
│       ├── auth.js
│       ├── predict.js
│       └── expert.js
│
├── images/
├── README.md
└── .gitignore

⚙️ How to Run Locally
1. Clone the repository
git clone https://github.com/Thejeswar8639/prawn-disease-prediction.git
cd prawn-disease-prediction

2. Setup backend
cd backend
pip install flask flask-cors google-genai

3. Set Gemini API Key

Windows (PowerShell):

setx GEMINI_API_KEY "your_api_key_here"


Restart terminal after this.

4. Run backend
python app.py


Backend runs at:

http://127.0.0.1:5000

5. Run frontend

Open index.html using Live Server (VS Code) or directly in browser.

📈 Future Improvements

✅ Integrate trained CNN model (.h5) for real disease prediction

⏳ Improve Farm Advisory module

⏳ Add database (MySQL / Firebase)

⏳ Deploy on Render / Vercel

⏳ Add mobile responsive dashboard

⏳ Real-time expert consultation

👨‍💻 Author

Thejeswar
3rd Year Student | AI & Web Development Enthusiast
GitHub: https://github.com/Thejeswar8639

⭐ If you like this project

Give it a ⭐ on GitHub to support the work!

🧠 Why this project is strong for resume

This project demonstrates:

Full-stack development skills

REST API building

AI API integration

Real-world problem solving

Clean UI/UX thinking

Git & GitHub workflow

Software architecture

If you want, next I can help you with:

📄 Resume content

🧠 Interview questions based on your project

🌐 Free deployment (live demo link)

🎯 Making your GitHub profile attractive
