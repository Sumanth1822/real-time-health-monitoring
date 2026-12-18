 Real-Time Health Monitoring & Predictive Analytics System

An interactive healthcare analytics application built using Python, Machine Learning, and Streamlit to monitor patient health readings, identify unusual patterns, and visualize health trends through an interactive dashboard.

 Project Overview

The Real-Time Health Monitoring & Predictive Analytics System** is a Data Science-based application designed to process and analyze patient health data.

The system takes health readings such as heart rate, oxygen saturation (SpO₂), body temperature, and blood pressure, processes the collected information, and identifies potentially unusual health patterns using anomaly detection techniques.

An interactive dashboard allows users to monitor health parameters, view patient-wise statistics, identify unusual readings, and download processed data.

The project demonstrates how Data Analytics and Machine Learning can support healthcare monitoring and data-driven decision-making.

Objectives

- Monitor important patient health parameters.
- Automate data preprocessing and validation.
- Identify potentially unusual health readings using Machine Learning.
- Visualize health trends through interactive dashboards.
- Generate meaningful insights from structured health data.
- Provide downloadable processed health records.

Key Features

1. Health Data Processing
- Loads patient health readings from CSV files.
- Handles missing and invalid values.
- Removes duplicate records.
- Converts and validates data types.

2. Health Parameter Monitoring
Monitors the following health indicators:

- Heart Rate (BPM)
- Oxygen Saturation (SpO₂)
- Body Temperature
- Systolic Blood Pressure
- Diastolic Blood Pressure

3. Machine Learning-Based Anomaly Detection
- Uses the Isolation Forest algorithm to identify unusual patterns in larger datasets.
- Applies illustrative threshold-based rules for smaller datasets.
- Highlights potentially unusual readings for further review.

4. Interactive Dashboard
- Displays important health statistics.
- Visualizes health parameters over time.
- Provides patient-wise filtering.
- Displays potentially unusual readings.
- Shows processed patient records.

5. Data Export
- Allows users to download processed health records in CSV format.

System Architecture

The application follows the workflow below:

       Patient Health Dataset
                 |
                 ▼
          Data Collection
                 |
                 ▼
        Data Preprocessing
                 |
       ┌─────────┴─────────┐
       ▼                   ▼
  Data Cleaning       Data Validation
       |                   |
       └─────────┬─────────┘
                 |
                 ▼
       Anomaly Detection
        (Isolation Forest)
                 |
                 ▼
        Health Data Analysis
                 |
                 ▼
       Interactive Dashboard
                 |
       ┌─────────┴─────────┐
       ▼                   ▼
  Health Trends       Anomaly Alerts
       |                   |
       └─────────┬─────────┘
                 |
                 ▼
          Data Export

Technologies Used

| Technology | Purpose |
| Python | Core programming language |
| Pandas | Data processing and manipulation |
| Scikit-learn | Machine Learning and anomaly detection |
| Isolation Forest | Identification of unusual data patterns |
| Streamlit | Interactive web application |
| Matplotlib | Supporting data visualization |
| CSV | Sample data storage and export |
| Git & GitHub | Version control and project hosting |

📂 Project Structure


Real-Time-Health-Monitoring-System/
│
├── app.py
│
├── data/
│   └── sample_health_readings.csv
│
├── src/
│   ├── __init__.py
│   ├── pipeline.py
│   └── metrics.py
│
├── documentation/
│   ├── Real-Time-Health-Monitoring-Project-Report.pdf
│   ├── 01_dashboard_execution.png
│   ├── 02_anomaly_alerts_execution.png
│   └── 03_processed_data_preview.png
│
├── requirements.txt
├── README.md
└── .gitignore

Installation and Setup

Prerequisites

Make sure the following are installed:

- Python 3.10 or above
- Visual Studio Code
- Git
- Internet connection for installing dependencies

Step 1: Clone the Repository
git clone https://github.com/YOUR-USERNAME/real-time-health-monitoring.git

Step 2: Navigate to the Project Folder
cd real-time-health-monitoring

Step 3: Create a Virtual Environment
python -m venv .venv

Step 4: Activate the Virtual Environment

For Windows PowerShell:
powershell
.venv\Scripts\activate

Step 5: Install Required Dependencies
pip install -r requirements.txt

Step 6: Run the Application
python -m streamlit run app.py

The application will open in your default browser.

If it does not open automatically, visit:
http://localhost:8501

Sample Dataset

The project includes a synthetic healthcare dataset containing:

- 120 health readings
- 8 sample patient identifiers
- Timestamp information
- Heart rate measurements
- Oxygen saturation levels
- Body temperature
- Blood pressure readings

The application also supports uploading custom CSV datasets.

Expected CSV Format

| Column | Description |
|---|---|
| patient_id | Unique sample patient identifier |
| timestamp | Date and time of reading |
| heart_rate | Heart rate in BPM |
| spo2 | Oxygen saturation percentage |
| temperature | Body temperature |
| systolic_bp | Systolic blood pressure |
| diastolic_bp | Diastolic blood pressure |

Project Screenshots

1. Dashboard Overview

Displays summary statistics and visualizations of patient health parameters.

![Dashboard Overview](documentation/01_dashboard_execution.png)

2. Anomaly Detection

Displays potentially unusual health readings identified by the detection pipeline.

![Anomaly Detection](documentation/02_anomaly_alerts_execution.png)

3. Processed Health Data

Displays a preview of cleaned and processed patient health records.

![Processed Data](documentation/03_processed_data_preview.png)

Expected Outcomes

- Simplified monitoring of patient health readings.
- Improved organization of healthcare data.
- Identification of potentially unusual patterns.
- Interactive visualization of health trends.
- Reduced manual effort in reviewing structured datasets.
- Support for data-driven healthcare analysis.

Future Enhancements

The project can be extended with:

- PostgreSQL integration for structured data storage.
- Apache NiFi for automated data ingestion.
- Apache Airflow for scheduled data pipeline orchestration.
- Integration with wearable health monitoring devices.
- Advanced Machine Learning models for predictive analytics.
- User authentication and role-based access control.
- Secure cloud deployment.
- Real-time streaming of health data.
 Applications

- Healthcare data analytics.
- Patient health monitoring demonstrations.
- Medical data visualization.
- Healthcare research and analysis.
- Machine Learning-based anomaly detection.
