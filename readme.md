# Healthcare Access Gap Analysis

**Author:** Jayesh Ranghera  
**Focus Region:** Germany & Europe  
**Domain:** Social Data Science | Public Health Analytics  
**Status:** Complete

---

## Project Overview

This project analyzes healthcare access in Germany using Eurostat data on demographics, hospital infrastructure, and healthcare workforce. The analysis examines trends from 2017-2020 and provides data-driven insights for healthcare policy evaluation.

### Key Research Questions
1. How has Germany's healthcare capacity evolved from 2017-2020?
2. What is the relationship between hospital beds and healthcare workers?
3. Does Germany meet WHO minimum standards for healthcare infrastructure?
4. What are the trends in healthcare resource availability?

---

##  Datasets

### 1. **Demographics** (`eurostat_demographics.csv`)
- Population data by region, age group, and gender
- Time period: 2015-2023
- ~58,000 records covering European regions

### 2. **Hospital Beds** (`eurostat_hospital_beds.csv`)
- Available hospital beds per 100,000 inhabitants
- Regional breakdown across Europe
- Time period: 2017-2021
- ~3,300 records

### 3. **Physicians** (`eurostat_physicians.csv`)
- Hospital employment data (Full-time equivalent)
- Focus on healthcare workforce availability
- Time period: 2012-2020
- ~900 records

**Source:** [Eurostat](https://ec.europa.eu/eurostat)

---

##  Project Goals

### Primary Objectives
- **Gap Identification:** Quantify healthcare access disparities across regions
- **Demographic Analysis:** Understand how population characteristics relate to healthcare availability
- **Trend Analysis:** Identify temporal patterns in healthcare infrastructure
- **Predictive Modeling:** (Optional) Forecast potential healthcare shortages

### Use Cases
- **Policy Making:** Support evidence-based healthcare resource allocation
- **Public Health Planning:** Identify high-priority intervention areas
- **Research:** Contribute to social data science literature on healthcare equity

---

##  Project Structure

```
healthcare-access-gap-analysis/
│
├── data/
│   ├── raw/                          # Original Eurostat datasets
│   │   ├── eurostat_demographics.csv
│   │   ├── eurostat_hospital_beds.csv
│   │   └── eurostat_physicians.csv
│   └── processed/                    # Cleaned datasets (generated)
│
├── notebooks/                        # Analysis notebooks (run in order)
│   ├── 01_data_exploration.ipynb     # Data understanding
│   ├── 02_data_cleaning.ipynb        # Data cleaning & filtering
│   ├── 03_feature_engineering.ipynb  # Create healthcare metrics
│   └── 04_analysis_visualization.ipynb # Analysis & visualizations
│
├── outputs/                          # Generated outputs
│   ├── figures/                      # Visualizations (PNG)
│   └── reports/                      # Summary reports (CSV)
│
├── src/                              # Source code modules
│   ├── data/
│   ├── preprocessing/
│   ├── features/
│   └── visualization/
│
├── main.py                           # Execute all notebooks
├── run_analysis.sh                   # Bash execution script
├── run_analysis.bat                  # Windows execution script
├── run_instructions.py               # Detailed usage guide
├── requirements.txt                  # Python dependencies
├── config.yaml                       # Configuration
└── README.md                         # This file
```

---

##  Getting Started

### Prerequisites
- Python 3.9+
- Jupyter Notebook
- pip or conda

### Installation

```bash
# Clone or download the repository
cd healthcare-access-gap-analysis

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Analysis

#### Option 1: Automated Execution (Recommended)

**Linux/Mac:**
```bash
chmod +x run_analysis.sh
./run_analysis.sh
```

**Windows:**
```cmd
run_analysis.bat
```

**Python:**
```bash
python main.py
```

#### Option 2: Manual Execution

```bash
# Start Jupyter
jupyter notebook

# Open and run notebooks in order:
# 1. notebooks/01_data_exploration.ipynb
# 2. notebooks/02_data_cleaning.ipynb
# 3. notebooks/03_feature_engineering.ipynb
# 4. notebooks/04_analysis_visualization.ipynb
```

#### Option 3: View Instructions

```bash
python run_instructions.py
```

### Expected Outputs

After running the analysis, you'll have:

**Processed Data** (`data/processed/`):
- `demographics_clean.csv`
- `hospital_beds_clean.csv`
- `physicians_clean.csv`
- `germany_demographics.csv`
- `germany_hospital_beds.csv`
- `germany_physicians.csv`
- `germany_healthcare_features.csv`
- `germany_summary.csv`

**Visualizations** (`outputs/figures/`):
- `beds_trend.png`
- `workers_trend.png`
- `combined_trends.png`
- `capacity_score.png`
- `component_scores.png`
- `yoy_changes.png`

**Reports** (`outputs/reports/`):
- `analysis_summary.csv`

---

##  Methodology

### 1. Data Exploration (`01_data_exploration.ipynb`)
- Load three Eurostat datasets
- Check structure, data types, and missing values
- Understand geographic and temporal coverage
- Identify Germany-specific data

### 2. Data Cleaning (`02_data_cleaning.ipynb`)
- Filter data for common time period (2017-2020)
- Handle missing values
- Standardize column names and region codes
- Create Germany-focused datasets
- Save cleaned data

### 3. Feature Engineering (`03_feature_engineering.ipynb`)
- Calculate **beds per 1,000 population**
- Calculate **healthcare workers per 1,000 population**
- Create normalized scores (0-1 scale)
- Compute **healthcare capacity score**
- Identify WHO standard compliance
- Calculate year-over-year changes

### 4. Analysis & Visualization (`04_analysis_visualization.ipynb`)
- Time series analysis of healthcare trends
- Capacity score evolution
- Component analysis (beds vs workers)
- Statistical summary and insights
- Generate professional visualizations
- Export summary reports

---

##  Key Findings

> **Note:** Run the notebooks to generate actual results. Below are placeholder insights that will be updated with real data.

### Healthcare Infrastructure Trends (2017-2020)

#### Hospital Beds
- **Average:** [X.XX] beds per 1,000 population
- **Trend:** [Increasing/Decreasing] by [X.X%]
- **WHO Compliance:** [Yes/No] - WHO recommends ≥3 beds per 1,000
- **Range:** [Min] to [Max] beds per 1,000

#### Healthcare Workers
- **Average:** [X.XX] workers per 1,000 population
- **Trend:** [Increasing/Decreasing] by [X.X%]
- **Growth Rate:** [X.X%] year-over-year

#### Healthcare Capacity Score
- **Average Score:** [0.XXX] (scale 0-1)
- **Overall Trend:** [Improving/Stable/Declining]
- **Assessment:** [High/Medium/Low] capacity

### Key Insights

1. **Infrastructure Adequacy**
   - Germany [meets/does not meet] WHO minimum standards
   - [Description of bed availability]

2. **Workforce Trends**
   - Healthcare workforce [growing/stable/declining]
   - [Impact on capacity]

3. **Capacity Evolution**
   - Healthcare capacity [improving/declining] over the study period
   - [Key drivers of change]

4. **Recommendations**
   - [Data-driven recommendation 1]
   - [Data-driven recommendation 2]
   - [Data-driven recommendation 3]

### Visualizations

Key plots generated in `outputs/figures/`:
- Time series of hospital beds availability
- Healthcare workers trend analysis
- Combined infrastructure view
- Healthcare capacity score evolution
- Year-over-year percentage changes

---

##  Technical Highlights

### Data Processing
- **Datasets merged:** 3 (Demographics, Hospital Beds, Physicians)
- **Time period analyzed:** 2017-2020 (4 years)
- **Focus region:** Germany
- **Total records processed:** ~60,000+

### Features Created
1. `beds_per_1000_pop` - Hospital beds per 1,000 people
2. `workers_per_1000_pop` - Healthcare workers per 1,000 people  
3. `healthcare_capacity_score` - Composite capacity metric (0-1)
4. `beds_score` / `workers_score` - Normalized component scores
5. Year-over-year change percentages

### Analysis Methods
- Time series trend analysis
- Statistical summaries
- Comparative analysis against WHO standards
- Capacity scoring and benchmarking

---

##  Technologies Used

### Core Libraries
- **Python 3.9+** - Programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Jupyter Notebook** - Interactive development

### Visualization
- **Matplotlib** - Plotting and visualization
- **Seaborn** - Statistical data visualization

### Data Processing
- **PyYAML** - Configuration management

### Development Tools
- **Git** - Version control
- **Virtual Environment** - Dependency isolation

---

##  Project Learnings

### Skills Demonstrated
 Data cleaning and preprocessing  
 Exploratory data analysis (EDA)  
 Feature engineering  
 Statistical analysis  
 Data visualization  
 Time series analysis  
 Public health metrics calculation  
 Project automation and reproducibility  
 Technical documentation

---

##  License

This project is for educational and portfolio purposes.

---

##  Future Improvements

Potential enhancements for this project:
- [ ] Expand analysis to NUTS2/NUTS3 regional level
- [ ] Include more European countries for comparison
- [ ] Add interactive dashboards (Plotly/Dash)
- [ ] Incorporate COVID-19 impact analysis (2020+)
- [ ] Regional clustering analysis
- [ ] Demographic correlation analysis (age structure impact)

---

##  Contact

**[Your Name]**  
📧 Email: jayeshranghera@gmail.com  
💼 LinkedIn: [\[linkedin.com/in/yourprofile\]  ](https://www.linkedin.com/in/jayesh-ranghera-9a2b08270/)
🔗 GitHub: [\[github.com/yourusername\]](https://github.com/jayeshranghera)  


---

##  Acknowledgments

- **Data Source:** [Eurostat](https://ec.europa.eu/eurostat) - European Statistics Office
- **Inspiration:** Public health research and healthcare policy analysis
- **WHO Standards:** World Health Organization healthcare benchmarks

---

**Last Updated:** 13 January 2026  
**Status:** Complete and Ready for Portfolio