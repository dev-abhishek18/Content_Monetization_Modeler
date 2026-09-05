# YouTube Monetization Modeler

> **End-to-end Machine Learning project that predicts YouTube ad revenue from video performance and audience attributes, with an interactive Streamlit application.**

## 📌 Project Overview

This project explores whether video-level performance metrics can be used to estimate **YouTube advertising revenue**.

The solution covers the complete machine-learning workflow:

**Raw Dataset → EDA → Preprocessing → Feature Engineering → Model Training → Evaluation → Streamlit Prediction App**

The application accepts video and audience inputs and returns an estimated ad-revenue value in **USD and INR**.

---

## 🎯 Business Problem

Content creators, media teams and digital businesses need to understand how audience engagement and video characteristics may influence monetization.

The project aims to build a regression-based prediction workflow that can help answer questions such as:

- How is estimated ad revenue related to views and engagement?
- Which video/category characteristics are associated with higher average revenue?
- Can a model estimate revenue for a new video's performance profile?
- How can a trained model be exposed through a simple business-facing interface?

> **Important:** Revenue prediction is an estimate produced by the trained model and should not be treated as guaranteed earnings.

---

## 🔎 Key Analytical & ML Questions

1. What does the distribution of ad revenue look like?
2. How are views, likes, comments and watch time related to monetization?
3. Which categorical variables contribute useful predictive information?
4. How does feature engineering affect model inputs?
5. Which regression approach performs best on the prepared dataset?
6. How should model performance be evaluated using MAE, RMSE and R²?
7. Can the trained model generate revenue estimates for new inputs?
8. How do average revenues differ across countries and categories?

---

## 🛠️ Tech Stack

| Area | Tools |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Visualization / EDA | Pandas, Matplotlib / notebook visualizations |
| Machine Learning | Regression models, model evaluation |
| Feature Engineering | Log transformation, engagement features, categorical encoding |
| Model Selection | Grid-search based model selection (as documented in the original project) |
| Deployment | Streamlit |
| Model Serialization | Pickle |
| Version Control | Git, GitHub |

---

## 📊 Dataset

The repository contains two CSV datasets:

- `data/youtube_ad_revenue_dataset.csv` — source dataset
- `data/cleaned_youtube_data.csv` — cleaned/preprocessed dataset

The application uses fields including:

- `views`
- `likes`
- `comments`
- `watch_time_minutes`
- `video_length_minutes`
- `subscribers`
- `category`
- `device`
- `country`
- `ad_revenue_usd`

The application also derives model features such as **engagement rate** and **log-transformed views** before prediction. fileciteturn19file0L2-L6

---

## 🔄 End-to-End ML Workflow

```text
YouTube Ad Revenue Dataset
          ↓
Data Cleaning & EDA
          ↓
Feature Engineering
          ↓
Categorical Encoding
          ↓
Regression Model Training
          ↓
Model Evaluation
          ↓
Best Model
          ↓
Streamlit Prediction App
```

### 1. EDA & Preprocessing

The project includes a dedicated notebook for exploratory analysis and preprocessing.

Typical preparation steps documented by the project include:

- Duplicate handling
- Missing-value handling
- Outlier analysis
- Numerical transformations
- Feature engineering
- One-hot encoding for categorical variables

### 2. Feature Engineering

The Streamlit application prepares prediction inputs using features such as:

- Engagement rate = `(likes + comments) / (views + 1)`
- Log-transformed views using `log1p(views)`
- Revenue-per-view feature alignment for the trained model

Categorical variables such as category, device and country are one-hot encoded and aligned with the model's expected feature set. fileciteturn19file0L2-L6

### 3. Model Building & Evaluation

The repository contains a dedicated model-building notebook: `notebooks/02_model_building.ipynb`.

The original project documentation describes a regression-model comparison workflow with evaluation using:

- **R²** — explained variance / goodness of fit
- **RMSE** — penalizes larger prediction errors
- **MAE** — average absolute prediction error

### 4. Streamlit Application

The application in `src/app.py` provides:

- Sidebar input form
- Video-performance inputs
- Category, device and country selectors
- Revenue prediction button
- Predicted revenue in USD and INR
- Input summary
- Dataset insight charts
- Top countries by average revenue
- Top categories by average revenue

The application loads the serialized best model and aligns incoming features with the model's expected feature columns before prediction. fileciteturn19file0L2-L6

---

## 📈 Application Outputs

### Revenue Prediction

Users enter a video's performance and audience characteristics, then receive an estimated:

- **Ad Revenue (USD)**
- **Ad Revenue (INR)**

### Dataset Insights

The application also provides quick comparisons of:

- Top countries by average ad revenue
- Top categories by average ad revenue

This combines predictive analytics with descriptive business analysis.

---

## 💡 Business Value

The project demonstrates how a machine-learning model can move beyond experimentation into a simple user-facing analytical tool.

Potential business uses include:

- Scenario-based revenue estimation
- Content monetization analysis
- Category benchmarking
- Audience-performance analysis
- Exploratory revenue planning

---

## 🧠 Skills Demonstrated

- Python programming
- Pandas and NumPy
- Exploratory Data Analysis
- Data preprocessing
- Missing-value handling
- Duplicate handling
- Outlier analysis
- Feature engineering
- Log transformation
- One-hot encoding
- Regression modelling
- Model evaluation
- Model selection
- Streamlit application development
- Predictive analytics
- Business interpretation
- Git/GitHub documentation

---

## 📁 Project Structure

```text
Content_Monetization_Modeler/
│
├── data/
│   ├── youtube_ad_revenue_dataset.csv
│   └── cleaned_youtube_data.csv
│
├── notebooks/
│   ├── 01_eda_preprocessing.ipynb
│   └── 02_model_building.ipynb
│
├── reports/
│   └── model_results_20251230_211452.csv
│
├── src/
│   └── app.py
│
├── requirements.txt
├── readme.md
└── README_backup_2026-09-05.md
```

> **Model artifact note:** `src/app.py` expects a serialized model at `models/best_model.pkl`. The current repository tree does not include that model file, so the deployed app requires the trained model artifact to be generated/restored before running locally. fileciteturn17file0L2-L2

---

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Ensure the trained model exists

The Streamlit application expects:

```text
models/best_model.pkl
```

Generate or restore this artifact using the model-building workflow before launching the application.

### 3. Start Streamlit

```bash
streamlit run src/app.py
```

---

## ⚠️ Reproducibility Notes

The application uses a serialized model and therefore depends on the model artifact being available with the expected feature schema.

For a production-quality implementation, it would also be useful to:

- Pin dependency versions
- Save the preprocessing pipeline together with the model
- Avoid manually hard-coded currency conversion rates
- Version model artifacts
- Add automated model validation
- Document the exact train/test split and evaluation results

---

## 🚀 Future Improvements

- Add model-performance comparison table to the Streamlit app
- Add feature-importance / explainability analysis
- Add confidence or prediction intervals where appropriate
- Automate retraining
- Add model versioning
- Add data-quality validation
- Add a dedicated analytics dashboard for revenue drivers
- Improve deployment configuration

---

## 📌 Conclusion

**YouTube Monetization Modeler** demonstrates an end-to-end predictive analytics workflow: from raw data preparation and feature engineering to regression modelling and an interactive Streamlit application.

The project showcases practical **Python, machine learning, data analysis, feature engineering, model evaluation and application-development skills** relevant to analytics and data-focused roles.

---

## 👤 Portfolio

**Abhishek Pal** — Data Analyst | SQL | Python | Power BI | Excel

Explore this project along with the other analytics projects in my GitHub portfolio.