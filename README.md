College FAQ Answering System Using NLP

1. Introduction

The College FAQ Answering System is a web-based application developed using Natural Language Processing (NLP). It helps students find answers to common college-related questions quickly and easily.

2. Objectives

- Provide quick answers to college-related questions.
- Reduce the effort of searching for information.
- Use NLP techniques to match user questions with stored FAQs.
- Develop a simple and user-friendly web application.

3. Technologies Used

- Python – Programming language
- Flask – Web framework
- HTML – Webpage structure
- CSS – Styling
- Pandas – Dataset handling
- Scikit-learn – TF-IDF and Cosine Similarity
- CSV – FAQ data storage

4. Working Methodology

1. The user enters a college-related question.
2. TF-IDF converts the question into numerical features.
3. Cosine Similarity compares it with stored questions.
4. The system identifies the most relevant matching question.
5. The corresponding answer is displayed.
6. If no relevant match is found, a message is displayed.

5. Main Features

- Simple user interface.
- NLP-based question matching.
- Automatic answer retrieval.
- College FAQ dataset.
- Relevant answer suggestions based on similarity.

6. Project Structure

College-FAQ-Answering-System/
│
├── app.py
├── faq_dataset.csv
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css

7. How to Run the Project

Step 1: Clone the repository.

git clone https://github.com/mhemashree510-design/College-FAQ-Answering-System.git

Step 2: Open the project folder.

cd College-FAQ-Answering-System

Step 3: Install dependencies.

pip install -r requirements.txt

Step 4: Run the application.

python app.py

Step 5: Open in your browser.

http://127.0.0.1:5000/

8. Expected Result

The application accepts college-related questions and displays the most relevant answers from the available FAQ dataset.

9. Future Enhancements

- Add more college-related FAQs.
- Support multiple languages.
- Improve question understanding.
- Introduce voice-based question input.
- Connect the application to a database.

10. Conclusion

The College FAQ Answering System provides an easy way to retrieve college-related information using NLP techniques. It demonstrates the practical use of Python and machine learning methods in developing a question-answering application.

---

Developed as an Academic Mini Project
