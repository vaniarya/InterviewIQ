# InterviewIQ – AI-Powered Interview Coach

InterviewIQ is an AI-powered interview evaluation platform that analyzes interview responses and provides personalized feedback to help users improve their communication and interviewing skills.

The application combines Hugging Face NLP models with Large Language Models (LLMs) to assess interview answers based on factors such as clarity, confidence, sentiment, and overall effectiveness.

---

## Features

- Evaluate written interview responses
- Perform sentiment analysis using Hugging Face transformers
- Generate AI-powered feedback and improvement suggestions
- Assess responses on multiple dimensions:
  - Clarity
  - Confidence
  - Relevance
  - Structure
- Interactive web interface built with Streamlit

---

## Demo Workflow

```text
Interview Question
        ↓
Candidate Response
        ↓
Hugging Face NLP Analysis
        ↓
LLM Evaluation
        ↓
Scores + Personalized Feedback
```

---

## Tech Stack

- Python
- Streamlit
- Hugging Face Transformers
- Gemini API / Local LLM / Hugging Face Inference API

---

## Project Structure

```text
InterviewIQ/
│
├── app.py                 # Streamlit application
├── evaluator.py           # LLM evaluation logic
├── sentiment.py           # Hugging Face analysis
├── prompts.py             # Prompt templates
├── requirements.txt
├── README.md
└── assets/
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/InterviewIQ.git
cd InterviewIQ
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## Application Preview

<img width="953" height="810" alt="Screenshot 2026-06-15 at 5 54 55 PM" src="https://github.com/user-attachments/assets/e531644b-64fd-43bc-bed8-7b4a52d586e1" />
<img width="832" height="622" alt="Screenshot 2026-06-15 at 5 55 23 PM" src="https://github.com/user-attachments/assets/4f6d9017-50b3-4e1b-b948-23c8c1de1394" />


---

## Use Cases

- Students preparing for campus placements
- Professionals practicing behavioral interviews
- Career counselors and trainers
- Anyone seeking structured interview feedback

---

## Future Improvements

- Voice-based mock interviews
- Resume-specific interview preparation
- STAR method evaluation
- Progress tracking dashboard
- Emotion detection
- Full conversational interview simulator
