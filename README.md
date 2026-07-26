<p align="center">
  <img src="assets/banner.png" alt="InsightFlow Copilot Banner" width="100%">
</p>

<h1 align="center">InsightFlow Copilot</h1>

<p align="center">
AI-Powered Business Intelligence Platform
</p>

<p align="center">
Transform raw CSV datasets into interactive dashboards, AI-generated insights, and executive PDF reports in seconds.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-blue?logo=plotly)
![Groq](https://img.shields.io/badge/Groq-LLM-orange)
![ReportLab](https://img.shields.io/badge/ReportLab-PDF-success)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

## Live Demo

https://insightflow-copilot.streamlit.app/

---

## Overview

InsightFlow Copilot is an AI-powered Business Intelligence platform that enables users to transform raw CSV datasets into meaningful business insights without writing code.

The application automatically profiles uploaded datasets, cleans duplicate records, generates interactive visualizations, produces AI-powered executive summaries, answers natural language questions about the data, and exports professional PDF reports for business stakeholders.

Designed with a modular architecture using Streamlit and Groq LLMs, InsightFlow Copilot demonstrates how modern AI can simplify exploratory data analysis and reporting workflows.

---

## Features

- 📂 Upload and analyze any CSV dataset
- 🧹 Automatic duplicate row detection and cleaning
- 📊 Dataset profiling with key statistics
- 📈 Automatically generated interactive visualizations
- 🤖 AI-powered executive summaries using Groq LLM
- 💬 Ask questions about your dataset in natural language
- 📄 Export professional executive PDF reports
- ⚡ Fast and responsive Streamlit interface
- 🏗️ Modular and scalable project architecture

---

## Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Frontend | Streamlit |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly |
| AI | Groq API (Llama 3.3 70B Versatile) |
| PDF Generation | ReportLab |
| Version Control | Git & GitHub |

---

## Project Structure

```text
InsightFlow-Copilot/
│
├── assets/
│   └──ai_summary.png
│   └──ask-ai.png
│   └──banner.png
│   └──home.png
│   └──overview1.png
│   └──overview2.png
│   └──pdf-preview1.png
│   └──pdf-preview2.png
│   └──visualizations.png
│
├── components/
│   ├── ai_summary.py
│   ├── charts.py
│   ├── chat.py
│   ├── overview.py
│   └── report_page.py
│
├── utils/
│   ├── ai_service.py
│   ├── alerts.py
│   ├── chart_generator.py
│   ├── cleaner.py
│   ├── data_loader.py
│   ├── data_quality.py
│   ├── dataset_analyzer.py
│   └── pdf_generator.py
│
├── docs/
│   ├── project_plan.md
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## Screenshots

### Home Page

![Home Page](assets/home.png)

---

### Dashboard Overview

![Overview](assets/overview1.png)
![Overview](assets/overview2.png)

---

### Interactive Visualizations

![Charts](assets/visualizations.png)

---

### AI Executive Summary

![AI Summary](assets/ai-summary.png)

---

### Ask AI

![Ask AI](assets/ask-ai.png)

---

### Generated PDF Report

![PDF Preview](assets/pdf-preview1.png)
![PDF Preview](assets/pdf-preview2.png)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/aashna1/InsightFlow-Copilot.git
```

Navigate to the project directory:

```bash
cd InsightFlow-Copilot
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## Usage

1. Upload a CSV dataset.
2. Explore the automatically generated dataset overview.
3. View interactive charts and visualizations.
4. Generate AI-powered executive insights.
5. Ask questions about your dataset using natural language.
6. Download a professional executive PDF report.

---

## Future Improvements

- Multi-file dataset analysis
- Advanced statistical insights
- User authentication
- Cloud database integration
- Dashboard customization
- Additional export formats (Excel, PowerPoint)
- Scheduled report generation

---

## License

This project is licensed under the MIT License.

See the `LICENSE` file for more details.

---

## Author

**Aashna Kashyap**

- GitHub: https://github.com/aashna1