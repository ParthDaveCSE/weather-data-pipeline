# 🌦️ Weather Data Engineering Pipeline

## 📌 Problem
Real-world weather data is inconsistent, noisy, and unreliable for machine learning models.

---

## 💡 Solution
Built a modular ETL pipeline using SQLite and Pandas that:

- Extracts raw data from a database  
- Cleans and standardizes inconsistent values  
- Validates data integrity  
- Performs feature engineering (time-based + lag features)  
- Outputs ML-ready datasets  

---

## 🏗️ Architecture

SQLite DB → SQL → Pandas → Cleaning → Validation → Feature Engineering → CSV Output

---

## ⚙️ Features

- ✅ CLI-based execution  
- ✅ File-based logging (`logs/pipeline.log`)  
- ✅ Data validation (schema enforcement)  
- ✅ Unit testing (pytest)  
- ✅ Modular pipeline design  

---

## 🚀 Sample Output

date,city,temperature,day_of_week,month,temp_lag_1,temp_ma_3
2023-03-03,Ahmedabad,35.55,4,3,33.00,33.76
2023-04-14,Ahmedabad,29.00,4,4,35.55,32.52
2023-05-23,Ahmedabad,34.27,1,5,29.00,32.94
2023-05-27,Ahmedabad,36.00,5,5,34.27,33.09
2023-06-09,Ahmedabad,38.00,4,6,36.00,36.09


---

## ▶️ How to Run

```bash
git clone https://github.com/ParthDaveCSE/weather-data-pipeline.git
cd weather-data-pipeline

pip install -r requirements.txt

python -m src.pipeline.data_pipeline \
  --input weather.db \
  --output data/processed/output.csv
```

## 🧪 Testing

```bash
pytest
```

## 🧠 Engineering Decisions

- Used SQL filtering to reduce memory load  
- Used reassignment over inplace to avoid silent corruption  
- Added validation to enforce data contracts  
- Used CLI to improve usability  
- Implemented logging for traceability  

## 📚 Key Learnings

- SQL + Pandas integration  
- Vectorization vs loops  
- Data validation & testing  
- Pipeline automation  
- System design thinking  

## 📄 License

This project is licensed under the MIT License.
