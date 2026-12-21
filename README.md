# Hotel Booking Cancellation Prediction

## Project Overview

This project analyzes historical hotel booking data and develops a Machine Learning classification model to predict whether a hotel reservation will be canceled.

The project follows a complete Data Science workflow, including data understanding, data cleaning, exploratory data analysis (EDA), feature preprocessing, model training, and evaluation.

## Business Problem

Hotel booking cancellations create uncertainty in occupancy planning, revenue management, and resource allocation.

This project aims to identify booking patterns associated with cancellations and build a predictive model that can support better reservation management decisions.

**Business Question:**

Can we predict whether a hotel reservation will be canceled based on its booking characteristics?

## Dataset

The project uses the Hotel Booking Demand dataset.

- Original records: 119,390
- Original features: 32
- Final cleaned records: 87,388
- Final cleaned features: 31
- Target variable: `is_canceled`

Target classes:
- `0`: Not Canceled
- `1`: Canceled

## Project Workflow

1. **Data Understanding:** Explore dataset structure, features, and data quality.
2. **Data Cleaning:** Remove duplicates, handle missing values, and investigate anomalies.
3. **Exploratory Data Analysis:** Analyze cancellation patterns and relationships between booking characteristics.
4. **Feature Preprocessing:** Apply numerical scaling and categorical encoding.
5. **Model Development:** Train a K-Nearest Neighbors classification model.
6. **Model Evaluation:** Evaluate predictions using accuracy, confusion matrix, precision, recall, and F1-score.
7. **Business Insights:** Translate findings into actionable recommendations.

## Key Findings

- Overall cancellation rate: 27.49%.
- City Hotel cancellation rate: 30.04%.
- Resort Hotel cancellation rate: 23.49%.
- Longer booking lead times were generally associated with higher cancellation rates.
- Transient customers recorded a cancellation rate of 30.11%.
- Non-refundable bookings showed a cancellation rate of 94.70%, requiring further investigation due to the relatively small segment size.

## Machine Learning Model

**Algorithm:** K-Nearest Neighbors (KNN)

**Configuration:**
- Number of neighbors: 5
- Distance weighting: Enabled
- Training/Test split: 80% / 20%
- Random state: 42

**Preprocessing:**
- StandardScaler for numerical features.
- OneHotEncoder for categorical features.
- Scikit-learn Pipeline to integrate preprocessing and classification.

## Model Performance

| Metric | Not Canceled | Canceled |
|---|---:|---:|
| Precision | 0.83 | 0.59 |
| Recall | 0.86 | 0.52 |
| F1-Score | 0.85 | 0.56 |

**Overall Accuracy: 77.11%**

The model performed better at identifying non-canceled bookings than canceled bookings. Further improvements are needed to increase cancellation detection performance.

## Business Recommendations

- Monitor reservations with longer lead times.
- Consider differences between City and Resort Hotel cancellation patterns.
- Investigate cancellation behavior across customer segments.
- Review deposit policies and cancellation patterns.
- Use predictions as decision-support information rather than the sole basis for booking decisions.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab
- Jupyter Notebook

## Repository Structure

```text
Hotel-Booking-Cancellation-Prediction/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── reports/
├── presentation/
├── images/
└── README.md
```

## Project Deliverables

- Jupyter Notebook containing the complete analysis and modeling workflow.
- Raw and cleaned datasets.
- Final project report.
- Project presentation.

## Limitations and Future Improvements

The current KNN model achieved 77.11% accuracy, but its recall for canceled bookings was 52%.

Future improvements could include:
- Evaluating alternative classification algorithms.
- Hyperparameter optimization.
- Feature engineering.
- Class imbalance handling.
- Further investigation of cancellation-related business factors.

## Dataset Source

Hotel Booking Demand Dataset – Kaggle.

Original dataset: https://www.kaggle.com/jessemostipak/hotel-booking-demand

---

**Project:** Hotel Booking Cancellation Prediction  
**Category:** Data Science | Machine Learning | Classification
