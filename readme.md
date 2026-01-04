# 🎯 Guess the Number – Flask Web Game

A simple and fun **Guess the Number** web game built using **Flask**, where players try to guess a randomly generated number within a limited number of attempts.  
The game includes multiple difficulty levels and provides helpful hints after each guess.

---

## 🚀 Features

- 🎮 Interactive web-based game
- 🎚️ Three difficulty levels:
  - **Easy**: Numbers from 1–50 (10 attempts)
  - **Medium**: Numbers from 1–100 (7 attempts)
  - **Hard**: Numbers from 1–200 (5 attempts)
- 💡 Hints after each guess (higher / lower)
- 🔄 Session-based game state
- 🎨 Clean and responsive UI with CSS styling

---

## 🛠️ Technologies Used

- **Python**
- **Flask**
- **HTML (Jinja2 Templates)**
- **CSS**
- **Flask Sessions**

---

## 📁 Project Structure

Guess_the_Number/
│
├── app.py
│
├── templates/
│ └── index.html
│
├── static/
│ └── style.css
│
└── readme.md



---

## ⚙️ Installation & Setup

1️⃣ Clone the repository


git clone https://github.com/your-username/guess-the-number.git
cd guess-the-number


2️⃣ Install dependencies


Make sure you have Python installed, then run:
pip install flask

3️⃣ Run the application


python app.py

4️⃣ Open in browser


Navigate to:
http://127.0.0.1:5000


🎮 How to Play


Choose a difficulty level.


Try to guess the secret number.


After each guess, you’ll get a hint:


📉 Too low


📈 Too high




Win by guessing correctly before running out of attempts.


Lose if attempts reach zero.



🔐 Notes


The game uses Flask sessions to store:


The secret number


Remaining attempts


Game state




The secret_key is hardcoded for learning purposes only.



🌱 Future Improvements


Add a Restart Game button


Add score tracking


Add sound effects


Deploy the app online (Render / Railway / PythonAnywhere)



👨‍💻 Author
Ahmed Toto