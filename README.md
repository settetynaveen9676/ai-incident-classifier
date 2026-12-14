\# AI-Powered Incident Classification and Resolution System



\## Overview

An NLP and machine learning-based application for automated

IT incident classification, priority prediction, and

rule-based resolution recommendations.



\## Technologies

\- Python

\- Natural Language Processing (NLP)

\- TF-IDF

\- Logistic Regression

\- Scikit-learn

\- Pandas and NumPy

\- Flask REST API

\- Pytest

\- Joblib



\## Features

\- Automated incident category classification

\- Priority prediction

\- Model confidence estimation

\- Rule-based resolution recommendations

\- REST API integration

\- Input validation and error handling

\- Automated software testing



\## Architecture

Incident Input -> TF-IDF -> ML Models ->

Category and Priority -> Resolution Recommendation



\## Installation

pip install -r requirements.txt



\## Model Training

python train\_model.py



\## Run Application

python app.py



\## API Endpoints

GET /health

POST /predict



\## Automated Testing

python -m pytest -v



\## Test Results

\- Total tests: 8

\- Passed: 8

\- Failed: 0

\- Execution time: 3.90 seconds



\## Limitations

\- Initial dataset contains 30 synthetic incident records.

\- Initial priority model accuracy: 55.56%.

\- Resolution recommendations are rule-based.

\- Further training and independent evaluation are required.

\- Intended for demonstration, not production deployment.



