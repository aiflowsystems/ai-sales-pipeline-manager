import csv
from pathlib import Path
from openai import OpenAI

client = OpenAI()

Path("pipeline_results").mkdir(exist_ok=True)

pipeline_summary_lines = []

with open("leads.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        company = row["company"]
        website = row["website"]

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": f"""
Analyze this company.

Company: {company}
Website: {website}

Provide:

- Likely Industry
- Automation Opportunities
- Potential Business Challenges

Keep the response concise.
"""
                }
            ]
        )

        enrichment = response.choices[0].message.content

        score = 50

        if "AI" in enrichment:
            score += 20

        if "automation" in enrichment.lower():
            score += 15

        if score >= 80:
            priority = "High Priority"
        elif score >= 60:
            priority = "Medium Priority"
        else:
            priority = "Low Priority"

        outreach_message = f"""Hello {company} Team,

I recently researched your company and noticed several opportunities where AI automation could help improve efficiency and reduce repetitive work.

I'd be happy to explore potential automation solutions relevant to your business.

Best regards,
Adam"""

        pipeline_report = f"""Company Pipeline Report

Company: {company}
Website: {website}

Lead Enrichment
===============

{enrichment}

Lead Score
==========

Score: {score}
Priority: {priority}

Suggested Outreach
==================

{outreach_message}
"""

        output_file = Path("pipeline_results") / f"{company}.txt"

        with open(output_file, "w", encoding="utf-8") as file_out:
            file_out.write(pipeline_report)

        print(f"Saved: {output_file}")

        pipeline_summary_lines.append(
            f"{company} - Score: {score} - {priority} - Saved to {output_file.as_posix()}"
        )

summary_report = "Sales Pipeline Summary Report\n\n" + "\n".join(pipeline_summary_lines)

with open("pipeline_report.txt", "w", encoding="utf-8") as report_file:
    report_file.write(summary_report)

print("Pipeline summary report generated successfully.")