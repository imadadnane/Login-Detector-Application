# Login Detector Application

Welcome to the **Login-Detector-Application** repository! This project implements a comprehensive security analytics tool designed to monitor, analyze, and detect anomalous login behaviors using data generation, machine learning, and interactive visualizations.

## 📌 Overview

The Login Detector Application simulates a security environment where user login activities are constantly monitored. It utilizes a robust Python backend to generate synthetic login data, classify behaviors using decision trees, and visualize the risk levels associated with different users. This project is ideal for understanding behavioral analytics and foundational cybersecurity detection mechanisms.

## 🚀 Key Features

- **Data Generation (`generate_data.py`)**: Automatically generates realistic synthetic login datasets, injecting various parameters such as location, time, and login success/failure rates.
- **Security Dashboard (`security_dashboard.py`)**: The core analytical engine that processes the generated data, evaluates risk scores, and detects anomalous patterns indicative of unauthorized access attempts.
- **Visualizations (`create_visualizations.py`)**: Leverages Python data visualization libraries to generate charts and graphs (e.g., `viz_user_risk_chart.png`, `viz_category_distribution.png`), providing a clear operational picture of the network's security posture.
- **Machine Learning**: Incorporates decision tree classifications (`viz_tree_classification.png`) to categorize login attempts based on historical patterns and risk indicators.
- **Standalone Executables**: The repository includes pre-compiled executables (`detector.exe`, `generate_data.exe`, `security_dashboard.exe`) for easy deployment on Windows environments without requiring a local Python setup.

## 📁 Repository Structure

- `src/` & `include/`: Source code directories for the application's components.
- `*.py`: The core Python scripts handling data generation, visualization, and the dashboard.
- `*.exe`: Standalone compiled binaries for Windows.
- `*.csv`: Output data files containing generated data, graph edges/nodes, and performance statistics.
- `*.png`: Rendered visualizations depicting risk charts, classification trees, and performance metrics.
- `Report/`: Directory intended for project documentation and analysis reports.

## 🛠️ Usage

### Running via Python
Ensure you have the necessary dependencies installed (e.g., `pandas`, `matplotlib`, `scikit-learn` if applicable).
1. Generate data: `python generate_data.py`
2. Run the dashboard: `python security_dashboard.py`
3. Generate Visualizations: `python create_visualizations.py`

### Running Executables (Windows)
Simply double-click the respective `.exe` files to run the data generator, the detector, or the security dashboard directly.