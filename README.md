<div align="center">

# 🚀 CrewAI YouTube Research & Blog Generator

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=28&pause=1000&color=22C55E&center=true&vCenter=true&width=900&lines=Multi-Agent+AI+Workflow;YouTube+Research+Automation;CrewAI+%2B+OpenAI+%2B+Python;Generate+Blogs+from+YouTube+Videos" />

<br>

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![CrewAI](https://img.shields.io/badge/CrewAI-Multi--Agent-success?style=for-the-badge)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-black?style=for-the-badge&logo=openai)
![YouTube](https://img.shields.io/badge/YouTube-Research-red?style=for-the-badge&logo=youtube)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</div>

---

## 📖 Overview

This project is an **AI-powered Multi-Agent System** built using **CrewAI** that researches videos from a YouTube channel and automatically generates high-quality blog content.

The workflow consists of:

🔍 **Research Agent**
- Searches YouTube videos
- Extracts relevant information
- Understands technical concepts

✍️ **Writer Agent**
- Converts research into engaging blog posts
- Creates structured summaries
- Produces Markdown-ready content

The project currently analyzes videos from:

### 🎥 Krish Naik's YouTube Channel

```python
YoutubeChannelSearchTool(
    youtube_channel_handle='@krishnaik06'
)
```

---
---

## 🎯 Features

### 🎥 YouTube Video Research

Search and analyze videos from a specific YouTube channel.

### 🤖 Multi-Agent Collaboration

Uses two specialized CrewAI agents:

| Agent | Responsibility |
|---------|---------------|
| Research Agent | Searches and analyzes videos |
| Writer Agent | Creates blog content |

### 🧠 Intelligent Content Extraction

- Topic-specific research
- Technical content understanding
- Structured summaries

### ✍️ Automated Blog Writing

- Markdown blog generation
- Human-readable content
- Easy-to-publish articles

### ⚡ CrewAI Orchestration

- Sequential workflows
- Agent memory
- Tool sharing
- Task delegation

---

## 🏗️ Architecture

```mermaid
flowchart LR

A[User Topic]
--> B[Research Agent]

B --> C[YouTube Search Tool]

C --> D[Video Analysis]

D --> E[Research Report]

E --> F[Writer Agent]

F --> G[Blog Generation]

G --> H[new-blog-post.md]
```

---

## 📂 Project Structure

```bash
CREWAI/
│
├── agents.py
├── tasks.py
├── tools.py
├── crew.py
│
├── .env
├── .gitignore
├── requirements.txt
│
├── output/
│   └── new-blog-post.md
│
└── README.md
```

---

## 🤖 Agents

### Research Agent

```python
role="Blog Researcher from Youtube Videos"
```

Responsibilities:

- Search videos
- Extract information
- Understand concepts
- Generate research insights

---

### Writer Agent

```python
role="Blog Writer"
```

Responsibilities:

- Create blog content
- Simplify technical topics
- Improve readability
- Produce final article

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/crewai-youtube-blog-generator.git

cd crewai-youtube-blog-generator
```

---

### Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Run Project

```bash
python crew.py
```

---

## 🔍 Example Usage

```python
result = crew.kickoff(
    inputs={
        "topic": "AI vs ML vs DL vs Data Science"
    }
)
```

---

## 📝 Sample Output

```markdown
# AI vs ML vs DL vs Data Science

Artificial Intelligence (AI) is the broad field
focused on creating systems capable of performing
tasks that normally require human intelligence.

Machine Learning (ML) is a subset of AI that
enables systems to learn from data and improve
without explicit programming.

Deep Learning (DL) is a subset of ML that uses
neural networks with multiple layers to solve
complex tasks such as image recognition and NLP.

Data Science combines statistics, machine learning,
and data engineering to derive meaningful insights
from data.
```

Generated automatically in:

```bash
new-blog-post.md
```

---

## 📊 Tech Stack

| Technology | Purpose |
|------------|----------|
| CrewAI | Multi-Agent Framework |
| OpenAI GPT-4 | LLM |
| YouTube Search Tool | Video Research |
| Python | Backend |
| Markdown | Blog Output |

---

## 🚀 Future Enhancements

- [ ] Streamlit Frontend
- [ ] Multiple YouTube Channels
- [ ] SEO Optimization
- [ ] PDF Export
- [ ] LinkedIn Post Generation
- [ ] Blog Publishing Automation
- [ ] Multi-Language Support

---

## 🤝 Contributing

Contributions are welcome.

```bash
Fork → Create Branch → Commit → Push → Pull Request
```

---

## ⭐ Support

If you found this project useful:

⭐ Star the Repository

🍴 Fork the Project

📢 Share with Others

---

<div align="center">



<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&pause=1000&color=22C55E&center=true&vCenter=true&width=600&lines=Multi-Agent+AI+Automation;CrewAI+Workflows;Happy+Coding!" />

</div>