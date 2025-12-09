<div id="top"></div>

<div align="center">

<h1>Car Price Prediction</h1>

**End-to-End Machine Learning Project**

<br>

<a href="https://hfpfalkez4gw8scypr3g76.streamlit.app/">
  <img src="https://img.shields.io/badge/DEMO-CANLI_İZLE-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo">
</a>

<br><br>

<em>Technologies Used:</em>

<img src="https://img.shields.io/badge/Python-3776AB.svg?style=for-the-badge&logo=Python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Streamlit-FF4B4B.svg?style=for-the-badge&logo=Streamlit&logoColor=white" alt="Streamlit">
<img src="https://img.shields.io/badge/Scikit_Learn-F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-Learn">
<img src="https://img.shields.io/badge/Pandas-150458.svg?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
<img src="https://img.shields.io/badge/NumPy-013243.svg?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy">
<img src="https://img.shields.io/badge/Git-F05032.svg?style=for-the-badge&logo=git&logoColor=white" alt="Git">

</div>
<br>

---

## Contents
- [Overview](#overview)
- [Problem](#problem)
- [Solution](#solution)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)

---

## Overview
**Car Price Prediction** is an AI-powered web application that estimates the market value of used cars based on their specifications. Leveraging a robust **Random Forest** model trained on over 100,000 real car records (UK Used Car Dataset), it provides instant and accurate price evaluations for both buyers and sellers.

**Input:** Vehicle details (Brand, Model, Year, Mileage, etc.)  
**Output:** Estimated Market Value (£)

---

## Problem
Determining the fair market value of a second-hand vehicle is often challenging due to:

- **Subjectivity:** Sellers often overvalue, and buyers undervalue based on opinions rather than data.
- **Complex Variables:** Mileage, engine size, fuel type, and age all interact in complex ways to determine price.
- **Market Fluctuations:** Static price guides may not reflect current market trends.
- **Time Consumption:** Manually researching similar listings takes hours.

---

## Solution

This project automates the valuation process using Machine Learning:

**User Input → Data Preprocessing → Random Forest Model → Price Prediction**

✅ **Instant Valuation:** Get a price estimate in seconds.  
✅ **Data-Driven:** Based on 100k+ actual sales records.  
✅ **User Friendly:** Simple web interface via Streamlit.  
✅ **High Accuracy:** Optimized model with ~96% explanation of variance ($R^2$).

---

## Key Features

| Feature | Description | Status |
|---------|-------------|---------|
| **Smart Price Estimation** | Instant prediction based on 7 key vehicle parameters | ✅ Completed |
| **Interactive UI** | User-friendly dashboard built with Streamlit | ✅ Completed |
| **Data Cleaning Pipeline** | Automated handling of null values and outliers | ✅ Completed |
| **Feature Engineering** | Dynamic calculation of vehicle age and usage stats | ✅ Completed |
| **Model Optimization** | Hyperparameter tuning for reduced size and high speed | ✅ Completed |
| **Cloud Deployment** | Accessible from any device via Streamlit Cloud | ✅ Completed |

---

## System Architecture

```mermaid

graph TD
    subgraph Client Side
    A[User Input] -->|Select Brand, Year, Mileage...| B(Streamlit Interface)
    end

    subgraph Server Side
    B -->|Dict Data| C{Inference Engine}
    C -->|Load| D[(RF Model & Features)]
    C -->|Calculate| E[Feature Engineering]
    E -->|Encode| F[One-Hot Encoding]
    F -->|Predict| G[Random Forest Regressor]
    end

    G -->|Estimated Price| B
    B -->|Show Result| A

```
