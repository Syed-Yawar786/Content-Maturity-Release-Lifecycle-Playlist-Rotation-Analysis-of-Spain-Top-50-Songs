Here’s a clean, professional **README.md** you can directly paste into your GitHub repo 👇

---

# 🎵 Spain Playlist Lifecycle Analysis

### Atlantic Recording Corporation – Internship Project

## 📌 Project Overview

This project analyzes the lifecycle behavior of songs in Spain’s Top 50 playlist to generate actionable insights for **Atlantic Recording Corporation**.

Unlike US/UK markets, Spain has:

* Strong Latin & regional influence
* Faster playlist rotation
* High sensitivity to new releases
* Unique behavior for explicit vs clean content

This project helps design **Spain-specific release and marketing strategies** using real playlist data.

---

## 🎯 Objectives

* Understand how long songs stay in the Top 50
* Analyze whether fresh or mature songs perform better
* Study lifecycle patterns (entry → peak → decline)
* Compare explicit vs non-explicit content
* Evaluate album vs single performance

---

## 📊 Dataset Description

| Column          | Description            |
| --------------- | ---------------------- |
| date            | Playlist snapshot date |
| position        | Rank (1–50)            |
| song            | Song title             |
| artist          | Artist name            |
| popularity      | Popularity score       |
| duration_ms     | Song duration          |
| album_type      | Single / Album         |
| total_tracks    | Album size             |
| is_explicit     | Explicit content flag  |
| album_cover_url | Artwork URL            |

---

## ⚙️ Methodology

### 1. Data Cleaning

* Converted dates to proper format
* Normalized song & artist names
* Validated 50 entries per day

### 2. Song Lifecycle Construction

For each song:

* Entry Date
* Exit Date
* Total Days on Playlist
* Peak Position
* Time to Peak

### 3. Churn Analysis

* Daily entries & exits
* Playlist rotation rate
* Stability vs volatility

### 4. Content Analysis

* Explicit vs clean songs
* Album vs single tracks
* Duration vs retention

---

## 📈 Key KPIs

* **Average Days on Playlist** → lifecycle length
* **Entry-to-Peak Time** → growth speed
* **Playlist Churn Rate** → rotation intensity
* **Retention Stability Index** → durability
* **Explicit Content Lifecycle Score**
* **Single vs Album Longevity Ratio**

---

## 📊 Visualizations

* Lifespan distribution of songs
* Peak position trends
* Time-to-peak analysis
* Playlist churn over time
* Explicit vs non-explicit comparison
* Album vs single performance

---

## 💻 Streamlit Dashboard Features

### 🔹 User Controls

* Date range filter
* Explicit content toggle
* Album type filter

### 🔹 Dashboard Modules

* KPI metrics
* Lifecycle distribution charts
* Playlist churn trends
* Top songs by longevity

---

## 🚀 How to Run the Project

### 1️⃣ Install dependencies

```bash
pip install pandas numpy matplotlib seaborn streamlit
```

### 2️⃣ Add dataset

Place:

```
Atlantic_Spain.csv
```

in the project folder.

### 3️⃣ Run EDA script

```bash
python eda.py
```

### 4️⃣ Run Streamlit app

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
📁 Spain-Playlist-Analysis
│
├── Atlantic_Spain.csv
├── eda.py
├── app.py
├── README.md
```

---

## 📌 Key Insights (Example – Replace with your results)

* Spain playlists favor **fresh releases** over long-running tracks
* High **playlist churn rate** indicates fast rotation
* Explicit songs show **different maturity patterns**
* Singles often outperform album tracks in retention

---

## 🎯 Conclusion

This project provides **lifecycle-based intelligence** for Spain’s music market.

It enables:

* Better release timing
* Optimized marketing strategies
* Smarter playlist targeting
* Region-specific decision making

---

## 👨‍💻 Author

**[Your Name]**
MSc Data Science Student
Internship Project – Atlantic Recording Corporation
