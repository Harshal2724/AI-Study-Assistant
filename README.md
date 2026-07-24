# 📚 AI Study Assistant

An AI-powered Study Assistant built using **Python, Streamlit, and Google Gemini AI** to help students learn smarter, practice effectively, and create personalized study plans.

This project combines multiple AI-powered learning tools into one application, making studying more interactive, personalized, and efficient.

---

# 🚀 Features

### 💡 Doubt Solver

* Ask academic questions in natural language.
* Get clear, AI-generated explanations.
* Stores previous doubts for future analysis.

---

### 📝 Quiz Generator

Generate quizzes instantly based on:

* Subject/Topic
* Difficulty Level
* Number of Questions
* Question Type (MCQ, True/False, Short Answer, etc.)

---

### 📖 Notes Generator

Generate well-structured study notes for any topic.

Features:

* Easy-to-understand explanations
* Key concepts
* Important points
* Markdown formatting

---

### 📄 Practice Paper Generator

Create complete exam-style practice papers.

Customizable options:

* Subject
* Topic
* Difficulty
* Number of Questions
* Exam Duration
* Total Marks

Includes:

* MCQs
* Fill in the Blanks
* True/False
* Short Answer Questions
* Long Answer Questions

---

### 📊 Student Analyzer

Analyzes the student's learning history using stored interactions.

The analyzer evaluates:

* Learning progress
* Strong topics
* Weak topics
* Quiz performance
* Areas needing improvement
* Overall study recommendations

---

### 📅 Personalized Study Plan Generator

Creates a personalized study schedule using:

* Student Analyzer report
* User goals and study preferences

The generated plan includes:

* Daily study schedule
* Priority topics
* Revision strategy
* Quiz recommendations
* Practice paper schedule
* Motivation and study tips

---

# 🛠 Tech Stack

* Python
* Streamlit
* Google Gemini AI
* JSON
* python-dotenv

---

# 📂 Project Structure

```text
AI-Study-Assistant/
│
├── app.py
├── Ai.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── memory/
│   ├── doubt_memory.json
│   ├── quiz_memory.json
│   ├── notes_memory.json
│   └── practice_memory.json
```

---

# ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/Harshal2724/AI-Study-Assistant.git
```

Move into the project folder:

```bash
cd AI-Study-Assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
streamlit run app.py
```

---

# 💻 How It Works

1. User selects a feature.
2. The application sends the request to Google Gemini AI.
3. Responses are generated based on the user's input.
4. Learning history is stored in JSON memory.
5. Student Analyzer evaluates learning progress.
6. Study Plan Generator creates a personalized learning roadmap using the analyzer report and the student's goals.

---

# 🎯 Future Improvements

* User Login System
* Progress Dashboard
* PDF Export
* Voice-Based Doubt Solving
* Flashcard Generator
* Subject-wise Analytics
* Cloud Database Integration
* Multi-language Support

---

# 🌟 Why This Project?

Most AI learning tools solve only one problem.

This project combines multiple AI-powered educational tools into a single platform that helps students:

* Understand concepts
* Practice effectively
* Analyze their learning
* Receive personalized study plans

The goal is to make learning more organized, efficient, and accessible.

---

# 👨‍💻 Developer

Developed by **Rudra Patil**

Built with Python, Streamlit, and Google Gemini AI.

---

⭐ If you found this project helpful, consider giving it a star on GitHub!
