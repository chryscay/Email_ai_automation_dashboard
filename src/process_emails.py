import json
import pandas as pd
from openai import OpenAI

client = OpenAI()

def load_emails(csv_path: str) -> pd.DataFrame:
    """
    Load the sample emails into a pandas DataFrame
    """
    df = pd.read_csv(csv_path)
    return df

def classify_emails_openai(subject: str, body: str)-> dict:
    """
    Use OpenAI to classify an email and extract structured info.
        
    The model returns JSON with:
    - category
    - priority
    - action_required
    - action_description
    - owner
    """
    #combine subject and body into one text block
    email_text = f"Subject: {subject}\n\nBody: {body}"

    system_prompt = """
You are an assistant that classifies internal emails for an investment fund.
For each email, you MUST return a JSON object with the following keys:
    
- "category": one of [
"Performance",
"Risk",
"Operations",
"Client Question",
"HR / Compliance",
"IT / Systems",
"Internal Priorities",
"General"
]
- "priority": one of ["Low", "Medium", "High"]
- "action_required": a boolean (true or false)
- "action_description": a short string (can be empty if no action)
- "owner": a short string like "Analyst", "Operations", "Client Services",
    "Risk / Trading", "IT", "HR", "Intern", or "General".
    
Respond with JSON ONLY. No explanations.
"""
        
    user_prompt = f"""
Classify the following email and extract the requested fields.

{email_text}
"""
    response = client.chat.completions.create(
        model = "gpt-4.1-mini",
        messages=[
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        temperature=0.0
    )

    content = response.choices[0].message.content.strip()

    #try to parse the JSON the model returns
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        # Fallback: if something goes wrong, return safe defaults
        print("Warning: could not parse JSON from model, using defaults.")
        data = {
            "category": "General",
            "priority": "Low",
            "action_required": False,
            "action_description": "",
            "owner": "General",
    }

    # Ensure all expected keys exist (defensive coding)
    default = {
        "category": "General",
        "priority": "Low",
        "action_required": False,
        "action_description": "",
        "owner": "General",
    }
    for key, value in default.items():
        data.setdefault(key, value)
    return data

def process_emails(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply OpenAI classification to each email and return an enriched DataFrame.
    """
    results = []

    for _, row in df.iterrows():
        info = classify_emails_openai(row["subject"], row["body"])
        results.append(info)
    
    results_df = pd.DataFrame(results)
    enriched_df = pd.concat([df, results_df], axis = 1)
    return enriched_df

def save_enriched_emails(df: pd.DataFrame, output_path: str) -> None:
    """
    Save the enriched DataFrame to a CSV file.
    """
    df.to_csv(output_path, index=False)
    print(f"Saved enriched emails to {output_path}")

if __name__ == "__main__":
    input_path = "../data/sample_emails.csv"
    output_path = "../data/enriched_emails.csv"

    emails_df = load_emails(input_path)
    enriched_df = process_emails(emails_df)

    #preview structured output
    print(enriched_df[[
        "id", "subject", "category", "priority",
        "action_required", "action_description", "owner"
    ]])
    
    save_enriched_emails(enriched_df, output_path)