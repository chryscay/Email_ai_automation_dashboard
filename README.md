#Email Automation & Summarization Dashboard

This project processes unstructured emails and converts them into structured, actionable insights.
It classifies emails by category, extracts action items, assigns priority levels, and generates a clean dataset you can use for dashboards or workflow automation.

## Project Overview

Modern teams receive hundreds of emails daily, making it difficult to track priorities and action items.
This project simulates an **AI-assisted email workflow**, transforming raw emails into structured data:

- Categorized emails (Performance, Risk, Operations, HR, Client Questions, etc.)
- Priority levels (High / Medium / Low)
- Action items extracted automatically
- Recommended owner/team
- Dashboard-ready CSV output for analysis and visualization

This version uses the OpenAI GPT-4.1-mini model to classify each email and return structured JSON.

## Core Features

- **Load & parse email data** from a CSV dataset
- **Classify emails** into meaningful categories
- **Detect action items** using OpenAI-powered classification
- **Assign priority levels and owners**
- **Export enriched emails** to a new CSV file
- **Dashboard-ready** (works with Google Sheets, Excel, Notion, etc.)

## Technologies Used

- **Python** (data processing)
- **Pandas** (tabular email processing)
- **OpenAI API** (optional upgrade for smarter classification)
	(Requires an OpenAI API key stored in the environment as OPENAI_API_KEY.
- **Zapier** (optional workflow automation)
- **Google Sheets / Excel** (dashboard visualization)

## How It Works

1. **Input Email Dataset**  
   The system starts with a CSV file containing raw email data, including the sender, subject line, body text, and timestamp.

2. **OpenAI-Powered Classification**  
   Each email is passed to the OpenAI GPT-4.1-mini model with instructions to return a structured JSON response.  
   The model classifies:
   - Category (e.g., Performance, Risk, Operations, Client Question)
   - Priority level (Low, Medium, High)
   - Whether follow-up action is required  
   - Recommended action summary  
   - Suggested owner/team

3. **JSON Parsing & Validation**  
   The script parses the model’s JSON response and applies fallback defaults if parsing fails to ensure reliability.

4. **Data Enrichment**  
   All AI-generated fields are merged back into the original DataFrame to create a fully enriched dataset.

5. **Output Export**  
   The final structured dataset is saved as `enriched_emails.csv`, which is ready for dashboarding or automation.

6. **Dashboard Visualization**  
   The enriched data is imported into Google Sheets/Excel, where charts and tables are created to show:
   - Email volume by category
   - Priority distribution
   - Action-required items
   - Team ownership of tasks

