#  Crop Price Prediction

A machine learning web application that predicts crop prices based on **place, crop, year, and rainfall**.

The project uses a **Random Forest Regression** model and provides price analysis with charts and statistics.

##  Features

- Crop price prediction
- Location-based prediction
- Rainfall-based prediction
- Random Forest ML model
- Price statistics
- Historical price visualization
- Price trend analysis

##  Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Pandas
- NumPy
- Scikit-learn
- Random Forest
- Matplotlib
- Joblib

##  System Architecture

                    ┌──────────────────────────┐
                    │      Farmer / User       │
                    │                          │
                    │  • Place                 │
                    │  • Crop                  │
                    │  • Year                  │
                    │  • Rainfall              │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │     Web Application      │
                    │                          │
                    │   HTML + CSS + JavaScript│
                    │   Flask Templates        │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │    Python Flask Backend  │
                    │         app.py           │
                    └────────────┬─────────────┘
                                 │
                    ┌────────────┴────────────┐
                    │                         │
                    ▼                         ▼
          ┌───────────────────┐    ┌────────────────────┐
          │  Data Processing  │    │  Trained ML Model  │
          │                   │    │                    │
          │ • Label Encoding  │    │ Random Forest      │
          │ • Input Handling  │    │ Regressor          │
          └─────────┬─────────┘    │ crop_data.pkl      │
                    │              └─────────┬──────────┘
                    │                        │
                    └──────────┬─────────────┘
                               ▼
                    ┌──────────────────────────┐
                    │    Price Prediction      │
                    │                          │
                    │  Predicted Crop Price    │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │     Results & Analysis   │
                    │                          │
                    │ • Predicted Price        │
                    │ • Average / Max / Min    │
                    │ • Volatility             │
                    │ • Trend                  │
                    │ • Price Ranges           │
                    │ • Visualizations         │
                    └──────────────────────────┘


          ┌────────────────────────────────────┐
          │       Model Training Pipeline      │
          │                                    │
          │        crop_data.csv               │
          │              │                     │
          │              ▼                     │
          │      Data Preprocessing            │
          │              │                     │
          │              ▼                     │
          │    Random Forest Regressor         │
          │              │                     │
          │              ▼                     │
          │        crop_data.pkl               │
          └────────────────────────────────────┘

 Project Structure

Crop-Price-prediction/
│
├── data/
│   └── crop_data.csv
│
├── model/
│   └── crop_data.pkl
│
├── templates/
│
├── app.py
├── data.py
├── train.py
├── run_local.py
├── requirements.txt
└── README.md

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/DJsuhas/Crop-Price-prediction.git
```

### 2. Open the Project

```bash
cd Crop-Price-prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://localhost:5000
```

## 🎥 Project Demo

[▶️ Watch the Project Demo](https://youtu.be/NQKCRwfyg8E?si=BXGgvg2lXbcjQC6L)

## 👨‍💻 Author

**Suhas D J**

GitHub: [DJsuhas](https://github.com/DJsuhas)