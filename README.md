# 🤖 Code Review AI Engine

An end-to-end full-stack project designed to provide intelligent code review suggestions using OpenAI. This application combines the power of **Flask (Python)** for AI services and **Spring Boot (Java)** for enterprise-level backend orchestration, with a plan to expand into frontend UI and cloud deployment.

---

## 📌 Project Objective

The goal is to build a **smart code-review engine** that:
- Accepts raw code as input
- Sends it to OpenAI for review and suggestions
- Processes and returns useful feedback
- Eventually stores the input/output and integrates with UI & CI tools

---

## 🏗️ Tech Stack

| Layer           | Technology             |
|----------------|------------------------|
| AI Service      | Python, Flask, OpenAI API |
| Backend         | Java, Spring Boot, Maven |
| Frontend (Planned) | React, Tailwind CSS (Coming Soon) |
| Database (Planned) | PostgreSQL or MongoDB |
| Deployment (Planned) | Render, Railway, or AWS EC2 |
| DevOps (Planned) | GitHub Actions, Docker |

---

## 🧱 Folder Structure

```text
code-review-ai-engine/
│
├── ai-service/           # Python Flask AI service
│   ├── app.py            # Main API server
│   ├── requirements.txt  # Python dependencies
│   └── ...
│
├── backend/              # Java Spring Boot backend (from mavenproject)
│   ├── src/main/java     # Your application logic
│   ├── pom.xml           # Maven config
│   └── ...
│
└── README.md             # This file
 
 
## 🔐 Privacy First

This project **does NOT expose your code to the internet by default**. You can:
- Use offline static analysis (e.g., Pylint, PMD)
- Add your own rules for Java, Python, or any language
- Opt-in to OpenAI only if desired (default: disabled)

---

## 🔄 How to Run

### 🧠 Run the AI Flask Service

>* cd ai-service  
>* python3 -m venv venv 
>* source venv/bin/activate  
>* pip install -r requirements.txt  
>* python3 app.py


### Runs at http://127.0.0.1:5000
>* Test with curl:
>* curl -X POST http://127.0.0.1:5000/suggest \
>* -H "Content-Type: application/json" \
>* -d '{"code": "for i in range(10): print(i)"}'


### ☕ Run the Java Backend (if needed)
>* cd backend 
>* mvn clean install 
>* mvn spring-boot:run 

### Future Enhancements
>* Add support for local CodeBERT inference 
>* Integrate Cyclomatic Complexity scoring 
>* Plugin system for user-defined rules (Java & Python)
>* Web-based UI for reviewing suggestions