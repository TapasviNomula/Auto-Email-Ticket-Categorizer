Auto Email / Ticket Categorizer
This repository contains my AI/ML internship assessment project.
The main objective of this project is to classify customer support tickets into Billing, Technical, HR and General categories.
I trained the model using TF-IDF Vectorizer and Logistic Regression.

The repository contains the following files:
Ticket_Categorizer.ipynb - Notebook used for data preprocessing, training and evaluation.
dataset.csv - Dataset used for training and testing the model.
model.pkl - Saved trained machine learning model.
tfidf.pkl - Saved TF-IDF vectorizer.
app.py - Simple Streamlit application for testing predictions.
requirements.txt - List of Python libraries required to run the project.

The model was evaluated on the dataset and achieved good prediction accuracy.
The project also includes confidence scoring, priority detection and human review for low-confidence predictions.
