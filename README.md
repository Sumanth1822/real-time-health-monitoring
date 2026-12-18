# Real-Time Health Monitoring & Predictive Analytics System

A beginner-friendly Data Science portfolio prototype built with Python, Streamlit, Pandas and Scikit-learn.

## What it does

- Loads sample patient vital-sign readings from CSV.
- Cleans missing/invalid rows and duplicate records.
- Displays heart rate, SpO₂, temperature and blood-pressure trends.
- Flags potentially unusual readings using simple demo rules for small datasets and Isolation Forest for larger datasets.
- Allows a user to upload another CSV and download processed results.
- Includes a button that appends two clearly synthetic readings to demonstrate a new-data workflow.

## Important limitations

This is an educational demonstration, not a clinical system or medical device. The sample data is synthetic. Anomaly flags are not diagnoses and must not be used for treatment decisions. Do not upload real patient-identifiable information. The Isolation Forest output is an unsupervised anomaly score, not a validated medical prediction model.

## Requirements

- Python 3.10 or newer
- Internet connection for installing packages

## Run on Windows (VS Code)

1. Extract the ZIP file.
2. Open the extracted `Real-Time-Health-Monitoring-System` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

6. Start the dashboard:

   ```powershell
   python -m streamlit run app.py
   ```

7. Your browser should open automatically. If not, open the Local URL printed in the terminal (usually http://localhost:8501).

## CSV format for uploads

The CSV must contain these columns:

`patient_id,timestamp,heart_rate,spo2,temperature,systolic_bp,diastolic_bp`

Example:

`P001,2026-12-01 09:00:00,78,98,36.8,118,76`

Use synthetic or properly de-identified data only.

## Project structure

```text
Real-Time-Health-Monitoring-System/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── sample_health_readings.csv
└── src/
    ├── __init__.py
    ├── metrics.py
    └── pipeline.py
```

## How to push to GitHub (easy method)

### Option A — GitHub website (no Git commands)

1. Sign in at https://github.com.
2. Click **New repository**.
3. Repository name: `real-time-health-monitoring`
4. Choose **Public** if you want recruiters to view it. Do not upload private data or secrets.
5. Click **Create repository**.
6. On the repository page, choose **Add file → Upload files**.
7. Extract this ZIP on your computer.
8. Drag the project files and folders into the upload area. Upload the contents of the project folder, not the ZIP itself.
9. Enter commit message: `Initial project upload`.
10. Click **Commit changes**.

### Option B — VS Code terminal

After extracting and opening the project folder in VS Code, run:

```bash
git init
git add .
git commit -m "Initial health monitoring project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/real-time-health-monitoring.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Create the empty GitHub repository first. If Git asks you to sign in, complete the browser authentication.

## Suggested resume description

**Real-Time Health Monitoring & Predictive Analytics System**  
Technologies: Python, Pandas, Scikit-learn, Streamlit

- Developed an interactive dashboard to visualize synthetic patient vital-sign readings and monitor trends.
- Implemented data cleaning, validation and anomaly detection using Python, Pandas and Isolation Forest.
- Added patient-level filtering, unusual-reading alerts and CSV export to support exploratory health-data analysis.

Only claim the technologies and features you have personally run and understood.
