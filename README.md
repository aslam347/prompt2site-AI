# 🚀 Prompt2Site – AI Website Generator

An **AI-powered website builder** that converts simple text prompts into fully functional, responsive websites using Large Language Models.

> 💡 Example Prompt:  
> **"Create a portfolio website for a photographer"**  
→ AI automatically generates layout, styling, structure, and content.

---

## 🌍 Live Demo (After Deployment)

Frontend: http://localhost:3000  
Backend API Docs: http://127.0.0.1:8000/docs  

---

## 🎯 Project Objective

Prompt2Site demonstrates how **Generative AI + Full Stack Engineering** can automate website development.

This project showcases:

- 🤖 AI Integration in Real Applications  
- 🧠 Prompt Engineering  
- ⚡ FastAPI Backend Development  
- 🎨 Frontend Development using React  
- 🔌 REST API Communication  
- 🏗 End-to-End Software Architecture  

---

## ✨ Key Features

✅ Natural language → full website generation  
✅ AI-generated HTML & CSS  
✅ Instant live preview  
✅ Download website as HTML file  
✅ Responsive design creation  
✅ Clean, production-ready code output  
✅ Frontend + Backend AI integration  

---

## 🧠 System Workflow

1. User enters website description  
2. React frontend sends prompt to backend  
3. FastAPI backend sends request to OpenAI model  
4. AI returns complete website code  
5. Website preview displayed instantly  
6. User downloads generated site  

---

## 🛠 Tech Stack

| Layer | Technology |
|------|------------|
| Frontend | React.js |
| Backend | FastAPI |
| AI Model | OpenAI GPT Model |
| API Calls | Axios |
| Styling | CSS |
| Server | Uvicorn |
| Version Control | Git & GitHub |

---

## 📁 Project Structure

```
prompt2site-ai/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── index.js
│   └── package.json
│
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/prompt2site-ai.git
cd prompt2site-ai
```

---

### 2️⃣ Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Create `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

Run server:

```bash
uvicorn main:app --reload
```

---

### 3️⃣ Frontend Setup

```bash
cd frontend
npm install
npm start
```

---

## 📡 API Endpoint

### POST `/generate-website`

**Request**
```json
{
  "prompt": "Create a business website for a cafe"
}
```

**Response**
```json
{
  "html": "<!DOCTYPE html>..."
}
```

---

## 🧩 Skills Demonstrated

- AI Application Development  
- REST API Design  
- Full Stack AI Integration  
- Prompt Engineering  
- Dynamic Content Rendering  
- Modern Web Architecture  

---

## 🚀 Future Enhancements

- Multiple design templates  
- Theme customization  
- Code editor inside app  
- Website hosting option  
- Save website history  
- User authentication  
- Database integration  

---

## 👨‍💻 Author

**Mohamed Aslam**  
AI Engineer | Data Science Enthusiast  

---

## 📜 License

MIT License

---

## ⭐ Why This Project is Impressive

Prompt2Site proves how **AI can automate software creation** by combining:

**AI + Backend APIs + Frontend UX + Real-world usability**

Perfect for showcasing skills for:

✔ AI Engineer  
✔ ML Engineer  
✔ Full Stack AI Developer  
✔ Generative AI Roles  

---
