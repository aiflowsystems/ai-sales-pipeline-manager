# AI Sales Pipeline Manager

An AI-powered sales pipeline automation tool that reads leads from a CSV file, enriches each lead, scores opportunities, assigns priorities, generates outreach messages, and creates summary reports.

## Features

- Read leads from a CSV file
- Analyze company data using OpenAI
- Generate lead enrichment insights
- Score leads automatically
- Assign priority levels
- Generate outreach messages
- Save individual pipeline reports
- Create a centralized pipeline summary report

## Technologies Used

- Python
- OpenAI API
- CSV Processing
- Pathlib
- File Handling
- Lead Enrichment
- Lead Scoring
- Sales Automation
- Workflow Automation

## Workflow

1. Read leads from `leads.csv`
2. Analyze company and website information
3. Generate lead enrichment insights
4. Calculate lead score
5. Assign priority level
6. Generate suggested outreach message
7. Save individual company pipeline reports
8. Generate centralized sales pipeline summary report

## Example Input

```csv
company,website
TechFlow,techflow.io
DataWorks,dataworks.ai
StartupX,startupx.io
```

## Example Output Structure

```text
ai-sales-pipeline-manager/
│
├── main.py
├── leads.csv
├── README.md
├── .gitignore
│
├── pipeline_results/
│   ├── TechFlow.txt
│   ├── DataWorks.txt
│   └── StartupX.txt
│
└── pipeline_report.txt
```

## Example Pipeline Summary

```text
Sales Pipeline Summary Report

TechFlow - Score: 85 - High Priority - Saved to pipeline_results/TechFlow.txt
DataWorks - Score: 65 - Medium Priority - Saved to pipeline_results/DataWorks.txt
StartupX - Score: 50 - Low Priority - Saved to pipeline_results/StartupX.txt
```

## Future Improvements

- CRM integration
- Lead scoring customization
- Website content scraping
- Automated follow-up generation
- Email sending integration
- Lead status tracking
- Dashboard interface
- Scheduled pipeline runs

## Author

Built by aiflowsystems