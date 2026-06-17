# 🤖 Project 3: AI Recommendation Logic – Tech Stack Recommender

**Author:** Mostafa Nassar
**Organization:** DecodeLabs AI Internship

## 📌 Project Overview

This project is an AI-based recommendation system that suggests the most suitable technology career paths based on a user's skills.

The system uses **TF-IDF** and **Cosine Similarity** to compare the user's skills with the skills required for different job roles and then recommends the top matching careers.

## 🚀 Features

* Loads job roles and required skills from a CSV file.
* Allows users to enter their skills.
* Uses AI techniques to calculate similarity scores.
* Recommends the top 3 matching career paths.
* Shows:

  * Match percentage
  * Matching skills
  * Skills that need improvement

## 🛠 Technologies Used

* Python
* Pandas
* Scikit-learn
* TF-IDF Vectorizer
* Cosine Similarity

## 🧠 How It Works

1. Load job roles and skills from `raw_skills.csv`.
2. Convert the skills into numerical vectors using TF-IDF.
3. Ask the user to enter their skills.
4. Compare the user's skills with each job role using Cosine Similarity.
5. Rank the job roles based on similarity scores.
6. Display the top 3 recommendations.

## 📂 Project Structure

```text id="d0rbjj"
Project3_TechStackRecommender/
│
├── project3.py
├── raw_skills.csv
└── README.md
```

## ▶️ How to Run

1. Install the required libraries:

```bash id="k4u00v"
pip install pandas scikit-learn
```

2. Run the program:

```bash id="kmpnd1"
python project3.py
```

## 💬 Example Input

```text id="65j3m7"
Python
SQL
Machine Learning
done
```

## 📈 Example Output

```text id="cqk6v7"
🥇 Rank 1: Data Scientist
Match Score: 85%

🥈 Rank 2: Backend Developer
Match Score: 60%

🥉 Rank 3: Data Analyst
Match Score: 45%
```

## 🎯 Learning Outcomes

Through this project, I learned how to:

* Build an AI recommendation system.
* Use TF-IDF for text processing.
* Calculate similarity using Cosine Similarity.
* Analyze and match user preferences with data.

## 📜 Conclusion

This project demonstrates how Artificial Intelligence can recommend career paths by analyzing user skills and comparing them with job requirements. It is a practical introduction to recommendation systems and content-based filtering techniques.
