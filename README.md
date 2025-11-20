
# Part 1 - 🌍 ESG Food & Emissions Dashboard (UK, 2005–2023)

This project analyses the relationship between **UK food prices, expenditure, and agricultural carbon emissions** using open datasets from **ONS** and **BEIS**.

![alt text](visuals/P1_overview.png)
---

## 📘 Project Overview
The goal is to showcase how food cost trends and emissions data can be combined to understand **sustainability challenges** in the UK food system.

**Key ESG focus areas:**
- **E (Environmental):** Carbon emissions from agriculture and waste  
- **S (Social):** Household food affordability and inflation  
- **G (Governance):** National self-sufficiency and trade patterns  

---

## 🗂 Data Sources
| Dataset | Source | Years | Description |
|----------|--------|--------|--------------|
| Food Expenditure | ONS | 2006–2023 | Household spending by category |
| Consumer price inflation tables| ONS |1988–2024| [UK inflation data including CPIH, CPI and RPI](https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceinflation)|
|Consumer price inflation time series|ONS |1996–2025| [Comprehensive database of time series covering measures of inflation data for the UK including CPIH, CPI and RPI](https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceindices)|
| CPIH Index | ONS | 1988–2024 | [Inflation index for food & beverages ](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/l523/mm23)|
| Chapter 14: The food chain | GOV.UK | 2021–2023   |[teValue added, employment, tradext](https://www.gov.uk/government/statistics/agriculture-in-the-united-kingdom-2023/chapter-14-the-food-chain#summary)|
| Agri-Food Sector | ONS/BEIS | 2005–2024 | Value added, employment, trade |
| Emissions | BEIS | 2005–2023 | Agriculture & waste CO₂e data |
|UK Local Authority Cardon Emissions | Power BI Analysis| 2005-2023|  [This Power BI dashboard presents CO₂e emissions across UK Local Authorities from 2005 to 2023](https://github.com/IrinaYadrikova/UK-Local-Emissions-Dashboard/blob/main/README.md)
|UK Household Food Analysis (1974–2023) | Power BI Analysis| 1974–2023| [This project analyses household food consumption and expenditure in the UK using PostgreSQL](https://github.com/IrinaYadrikova/food-household-analysis/blob/main/README.md)|
| UK local authority and regional greenhouse gas emissions statistics, 2005 to 2023 | ONS | 2005–2023 |  [Department for Energy Security and Net Zero](https://www.gov.uk/government/statistics/uk-local-authority-and-regional-greenhouse-gas-emissions-statistics-2005-to-2023)|
|Waste collection and recycling data|UK Open Government Licence (OGL)|2005-2023| [WasteDataFlow - Local Authority waste management](https://ckan.publishing.service.gov.uk/dataset/waste-data-flow)|
---

##  Data Structure
| Column | Description |
|---------|-------------|
| Year | Common time key |
| CPIH_Food_Index | Inflation index (base 2015=100) |
| Food_Expenditure (£m) | Spending on food & drinks |
| AgriFood_GVA (£m) | Economic value added by sector |
| Agriculture_Emissions (kt CO₂e) | Annual GHG emissions |
| Waste_Emissions (kt CO₂e) | Emissions from waste sector |
| Carbon_Intensity | CO₂e per £m GVA |

---
## Understanding CPIH Index
---

## 🧮 Understanding the CPIH Index

**CPIH** stands for *Consumer Prices Index including owner occupiers’ Housing costs*.  
It is one of the main measures of inflation in the UK, published by the **Office for National Statistics (ONS)**.

###  What it shows
The CPIH measures how the **average prices of goods and services purchased by households** change over time.  
It extends the basic CPI by also including **housing costs** for people who own their homes, making it a more realistic measure of the **cost of living**.

###  In this project
We use:
> **CPIH Index 01: Food and Non-Alcoholic Beverages, 2015 = 100**

This means:
- The base year (2015) equals **100**.  
- If the index value for 2023 is **132.6**, food prices are **32.6% higher than in 2015**.  
- If it was 50 in 1990, prices were **half of what they were in 2015** (in relative terms).

| Year | CPIH Index | Interpretation |
|------|-------------|----------------|
| 2015 | 100.0 | Base year |
| 2020 | 104.0 | Prices 4% higher than 2015 |
| 2023 | 132.6 | Prices 32.6% higher than 2015 |

###  Why CPIH matters for ESG analysis
- **Social (S):** It shows how affordable essential goods like food are for UK households.  
- **Environmental (E):** Comparing food price inflation with agricultural emissions reveals whether sustainability policies affect food production costs.  
- **Governance (G):** Helps track long-term economic resilience in the UK food sector.
### CPI vs. CPIH
What's the Difference?

[The Consumer Price Index (CPI) and the Consumer Price Index ](https://thisvsthat.io/cpi-vs-cpih)including owner-occupiers' housing costs (CPIH) are both measures of inflation that track changes in the prices of goods and services over time.

---

##  Extracting and Preparing Agri-Food Sector Data (ONS Table 14.1)

The **Agri-Food Sector dataset (ONS Table 14.1)** forms the *economic foundation* of this ESG analysis.  
It provides essential indicators describing how the UK’s food system contributes to the economy, employment, and trade, as well as household food consumption and national self-sufficiency.

###  Key Indicators Extracted
| Table | Indicator | Column Name |
|--------|------------|--------------|
| 14.1a | Agri-food sector gross value added (GVA) | `AgriFood_GVA (£m)` |
| 14.1b | Workforce in the food sector | `AgriFood_Employment (‘000)` |
| 14.1c | Imports and exports of food, feed, and drink | `Food_Imports (£m)`, `Food_Exports (£m)` |
| 14.1d | UK food self-sufficiency ratio | `Self_Sufficiency (%)` |
| 14.1e | Household expenditure on food and non-alcoholic drinks | `Household_Food_Spend (£m)` |

---

###  Data Preparation Steps (Power Query)
Each section (Table 14.1a–e) was cleaned and transformed using **Excel Power Query**:

1. **Load** the raw sheet via  
   *Data → Get & Transform → From Table/Range.*
2. **Remove extra header rows** and use the first row of data as column headers.
3. **Transpose** each section so that *years* (2005–2024) become a single column.
4. **Rename** the relevant row (e.g., “Agri-food sector’s contribution…”) to its indicator name.
5. **Keep only the relevant numeric row** for each table (e.g., total GVA or % of all food).
6. **Merge all cleaned tables** by the column `Year` using a *Left Outer Join*.
7. **Load the merged dataset** into a new sheet named `ESG_Food_Economic_Data`.

---

### Integration with Other Data
The final output (2005–2024) aligns with the **CPIH Index** and **BEIS Emissions** datasets.  
By merging them on the `Year` field, the resulting master dataset enables ESG-relevant analysis such as:

- **Economic productivity vs. emissions intensity**  
- **Household affordability vs. inflation**  
- **Trade balance vs. food self-sufficiency**

This combination provides a holistic perspective of the **Environmental, Social, and Economic** dimensions of the UK food system.

The ‘expenditure’ spreadsheets give the average amount spent in pence per person per week on each type of food and drink.

---
### 🧮 DAX Measures and Model Organisation

All analytical calculations are stored in a dedicated **_Measures** table to ensure a clean and professional Power BI data model.  
Measures are grouped into thematic **Display Folders** for easy navigation and maintenance.

**Folder structure:**
- **Affordability:** CPIH Food Index, Food Spend (£m)  
- **Economy:** AgriFood GVA (£m), Imports (£m), Exports (£m), Trade Gap (£m), Self-Sufficiency (%)  
- **Emissions:** Agricultural and Waste Emissions (kt CO₂e), Total Emissions, Carbon Intensity (kt per £m)  
- **Growth:** Year-over-Year changes in CPIH, Emissions, and GVA  

This structure follows a **semantic-layer approach**, separating calculations from raw data (`ESG_dataset`) and enabling consistent KPI logic across visuals.

Each measure was created using **DAX** (Data Analysis Expressions) to calculate:
- Aggregated totals and averages (e.g., GVA, Emissions)  
- Derived indicators (e.g., Carbon Intensity, Trade Gap)  
- Year-over-year performance metrics (% change vs previous year)

This approach mirrors industry best practices for enterprise reporting — improving scalability, readability, and auditability of ESG analysis.

---
# Page 1 — Overview (ESG Scorecard). Tracking Economic Growth vs Environmental Impact  

## **Overview**

This interactive **Power BI dashboard** visualises the relationship between **economic growth** and **environmental impact** in the **United Kingdom (2005 – 2023)**.  

It explores how progress in **Gross Value Added (GVA)**, **emissions**, and **food self-sufficiency** interact, offering insight into whether growth aligns with sustainability goals.  

![alt text](visuals/Overall.png)
---

## 📊 Key Performance Indicators  

| KPI | Description | Desired Trend |
|------|--------------|----------------|
| **Emissions (kt CO₂e)** | Total greenhouse-gas emissions (kilotonnes CO₂ equivalent). | ↓ Decrease |
| **GVA YoY %** | Year-on-year growth in Gross Value Added. | ↑ Increase |
| **CPIH YoY %** | Inflation rate (Consumer Prices Index incl. housing). | ↓ Decrease |
| **Self-Sufficiency %** | UK-produced share of total food supply. | ↑ Increase |
| **Carbon Intensity (kt per £m)** | Emissions per £1 million GVA — efficiency indicator. | ↓ Decrease |

---

## 🎨 Design & Branding  

Follows the **Office for National Statistics (ONS)** visual identity for credibility and clarity.  



---

## 🧠 Key Insights  

> Between **2005 and 2023**, emissions **increased by 3.6 %**, while **GVA grew by 4.8 %**.  
> The UK achieved **moderate economic growth** with a **relatively stable emissions trend**, suggesting partial **decoupling of growth from environmental impact**.  
> Further improvement in **carbon intensity** is needed for long-term sustainability.  

---

## ⚙️ Data Sources  

- **Office for National Statistics (ONS)** – CPIH Index, Food Expenditure, Economic Indicators  
- **BEIS / DEFRA** – Greenhouse Gas Emissions (kt CO₂e)  
- **FAO** – Food self-sufficiency estimates  

All data are open-source and publicly available.  

---

## 🧩 Technical Details  

- **Tool:** Power BI Desktop  
- **Data Model:** Star Schema with `_Measures` table (Economy, Emissions, Growth folders)  
- **Transformations:** Power Query & DAX  
- **Conditional Formatting:** Teal = Positive  |  Purple = Negative  
- **Theme:** Custom ONS-style JSON colour theme  

---

## 🧾 Example Insight Measure  

```DAX
ESG_Insight =
"Between " & MIN(ESG_dataset[Year]) & " and " & MAX(ESG_dataset[Year]) &
", emissions " &
IF([Emissions YoY %] < 0, "decreased", "increased") &
" by " & FORMAT([Emissions YoY %], "0.0%") &
" while GVA changed by " & FORMAT([GVA YoY %], "0.0%") & "."
```

---
#  Page 2 — ESG – Food Affordability and Inflation Trends (2005–2023)
Tracking food price inflation and consumer spending responses over time.

![](visuals/P2_Affordability.png)

### Purpose:
This dashboard explores the relationship between UK food price inflation and household food spending from 2005 to 2023 to assess changes in social affordability.
## Key Features and Insights
**KPIs:**

**CPIH YoY %** – annual food price inflation

**Food Spend (£m) and Food Spend YoY %** – total and annual change in household food expenditure

**Average Weekly Food Cost** – consumer-level spending indicator

**Dual-axis chart**: CPIH Index (2015 = 100) vs Food Spend (£m) showing the link between inflation and spending over time.

**Waterfall chart**: Year-on-year CPIH change (%) highlighting inflation peaks and declines.

**Dynamic Insights**:

**📈 Largest CPIH spike** – identifies the year with the sharpest food inflation increase.

**💸 Spending response** – compares annual food spending vs inflation to assess real affordability.

**📊 Real affordability trend** – summary of overall trend between selected years.


**Automatic Narrative Text (DAX)**:
Custom DAX measures generate contextual messages such as
“Food spend rose +12.6% but below inflation (+14.5%) → real affordability decline.”
```
📊 Real Affordability Trend =
VAR StartYear = MIN('ESG_dataset'[Year])
VAR EndYear = MAX('ESG_dataset'[Year])

-- CPIH Index at Start and End (respects slicers)
VAR StartCPIH =
    CALCULATE(
        MAX([CPIH Food Index]),
        FILTER(VALUES('ESG_dataset'), 'ESG_dataset'[Year] = StartYear)
    )
VAR EndCPIH =
    CALCULATE(
        MAX([CPIH Food Index]),
        FILTER(VALUES('ESG_dataset'), 'ESG_dataset'[Year] = EndYear)
    )
VAR CPIHChange = DIVIDE(EndCPIH - StartCPIH, StartCPIH)

-- Food Spend at Start and End (respects slicers)
VAR StartSpend =
    CALCULATE(
        MAX([Food Spend (£m)]),
        FILTER(VALUES('ESG_dataset'), 'ESG_dataset'[Year] = StartYear)
    )
VAR EndSpend =
    CALCULATE(
        MAX([Food Spend (£m)]),
        FILTER(VALUES('ESG_dataset'), 'ESG_dataset'[Year] = EndYear)
    )
VAR SpendChange = DIVIDE(EndSpend - StartSpend, StartSpend)

-- Text summary
VAR Summary =
    IF(
        SpendChange > CPIHChange,
        "📊 Real affordability improved between " &
        StartYear & " and " & EndYear &
        ": food spending grew " & FORMAT(SpendChange, "+0.0%") &
        " vs inflation " & FORMAT(CPIHChange, "+0.0%") & ".",
        "📊 Real affordability declined between " &
        StartYear & " and " & EndYear &
        ": food spending grew " & FORMAT(SpendChange, "+0.0%") &
        " but inflation rose faster (" & FORMAT(CPIHChange, "+0.0%") & ")."
    )

RETURN
IF(
    HASONEVALUE('ESG_dataset'[Year]),
    "📊 Select a range of years for trend summary.",
    Summary
)
```

# **Page 3 – Emissions & Productivity (Environmental)**  

This page tracks agricultural productivity alongside carbon performance, analysing how economic growth interacts with emissions.

![alt text](visuals/N_P3_Environmental.png)
---

### **Features**
- 📈 **Dual-axis line chart:** *Total Emissions (kt)* vs *AgriFood GVA (£m)* — highlights the relationship between productivity growth and emission trends.  
- 🌿 **Carbon Intensity trend visual:** *kt CO₂e per £ output*, showing improvements or deterioration in efficiency over time.  
- ⚙️ **Dynamic insight card:** Automatically generated via DAX —  
  *“Carbon intensity improved/worsened between selected years…”*  
**Example Insight Output:**  

> 🌿 *Carbon intensity improved between 2005 and 2023 by 0.08 kt per £m.*  
> ⚖️ *Between 2005 and 2023, productivity rose +106.1% while emissions fell −24.9% — strong decoupling of growth from impact.*
---

# **Page 4 – Food Security & Trade (Governance)**  

This page analyses the relationship between the UK's food self-sufficiency and its trade gap, highlighting import dependency and market resilience from 2005 to 2023.

![alt text](visuals/P4_Governence.png)
---

### **Features**
- 📊 **Bar/Line combo:** *Imports vs Exports* with an overlaid *Trade Gap (£m)* line to visualise the balance of food trade.  
- 📈 **Line chart:** *Self-Sufficiency (%)* showing the proportion of domestically produced food relative to total consumption.  
- ⚖️ **Scatter plot:** *Self-Sufficiency (%)* vs *Trade Gap (£m)*, labelled by year (key turning points: 2008, 2016, 2020–2023) to show structural trends.  
- 💬 **Dynamic DAX insight:**  
  *“Trade gap widened even as self-sufficiency improved — structural import dependence persists.”*  
 
---

### **Example Insight Output**
> ⚖️ *Between 2005 and 2023, self-sufficiency fluctuated modestly while the trade gap widened — indicating persistent import dependency despite stable domestic production.*  
---

### **Purpose**
To evaluate how shifts in domestic food production influence the UK’s trade performance and resilience to global supply disruptions, linking the “Governance” dimension of ESG to long-term food policy sustainability.

# 🧾 README Entry — Tooltip Page  
### **Tooltip Page – Year Snapshot (400×300)**  

The *Year Snapshot* tooltip provides an instant overview of key ESG indicators when hovering over any year in the main visuals.  

![alt text](visuals/Snapshot.png)
---
### **Purpose**
To let users instantly explore annual ESG performance in context — connecting environmental, social, and governance metrics in one hover view.

### **Features**
- 🪶 **Compact 400×300 layout** designed for contextual insights without interrupting user flow.  
- 📊 **Dynamic year-based metrics:**
  - Total Emissions (kt)  
  - AgriFood GVA (£m)  
  - CPIH YoY %  
  - Food Spend YoY %  
  - Self-Sufficiency (%)  
- 📈 **Mini spark lines (5-year trends)** for each KPI to show recent direction and volatility.  
- ⚙️ **Enabled as tooltip** via *Page Information → Tooltip = On* and assigned to main visuals.  

---

# 🎯 Scenario Insight — Target Carbon Intensity Improvement (What-If Analysis)

![alt text](visuals/P5_Scenario.png)

### **Purpose**
This interactive scenario adds a decision-support layer to the ESG dashboard.  
It models how reductions in **carbon intensity (kt per £m GVA)** could translate into total **emission savings (kt CO₂e)**, assuming constant productivity.

---

### **Features**
- 🧮 **What-If Parameter:**  
  *Target Carbon-Intensity Improvement (%)* created via  
  `Modeling → New Parameter → Numeric (0–20%) → Increment: 1%`.
  
- 🔢 **Dynamic DAX measures:**
  ```DAX
  Target CI Reduction % :=
      SELECTEDVALUE('CI Parameter'[CI Parameter Value], 0)

  Target Carbon Intensity :=
      [Carbon Intensity (kt per £m)] * (1 - [Target CI Reduction %])

  Implied Emissions (kt) :=
      [Target Carbon Intensity] * [AgriFood GVA (£m)]

  Savings vs Current (kt) :=
      [Total Emissions (kt)] - [Implied Emissions (kt)]



# 🔍 Data Quality & Audit Panel (Hidden Page)

![alt text](<visuals/P6_Audit Panel.png>)

## **Purpose**
To strengthen report credibility by documenting data sources, coverage, and basic validation checks.  
---

### **Setup Steps**

1. **A new page**  - Name it `_Audit_Panel`  
   
2. **Text Box – "Data Sources & Context"**

3. **Data Coverage Table**  
Create a table visual with:
- Columns: `Year`, `[Total Emissions (kt)]`, `[AgriFood GVA (£m)]`, `[CPIH Food Index]`
- With conditional formatting:
  - Highlight **missing or blank** cells (grey)
  - Highlight **negative** values (red)
- Blank check:
  ```DAX
  Data_Quality_Issues =
  VAR Missing = COUNTBLANK('ESG_dataset'[Year])
  VAR Negatives = CALCULATE(COUNTROWS('ESG_dataset'), 'ESG_dataset'[AgriFood_GVA (£m)] < 0)
  RETURN
      "Missing years: " & Missing & " | Negative values: " & Negatives
  ```
4. **Unit Consistency Note**

5. **Data Validation Badge**:  
Use a shape or icon that dynamically changes colour based on the `Data_Quality_Issues` output.  
- 🟢 "All checks passed"  
- 🟠 "Minor gaps"  
- 🔴 "Review required"

# Part 2 -  ♻️ ESG-Ready Environmental Dataset (2005–2023)


## ⚙️ Purpose and Workflow
The goal is to **combine all yearly waste datasets (2005–2023)** into a single, consistent **ESG-ready file** to support environmental dashboards and sustainability analysis in **Power BI**, **Excel**, or other analytical tools.

### 📁 Workflow
1. Place each year’s raw file in  
   `ESG_Waste_Project/raw_data/`
2. **Power Query** or **Python automation** applies the same transformation logic to every file.  
3. The combined dataset is exported to  
   `ESG_Waste_Project/processed_data/UK_Waste_Combined_2005_2023.csv`
4. The dataset refreshes automatically when new files are added, keeping the ESG dashboard always up-to-date.

---

## 🧾 Data Structure
| Column | Description | Units |
|:-------|:-------------|:------|
| **Authority** | Local or Unitary Authority name | – |
| **Waste_tonnes** | Total municipal waste collected | tonnes |
| **Year** | Reporting year (2005–2023) | – |

---

# 🌍 Correlations, Regional View & Deeper Insights

## 🎯 Main Goal
To connect **economic (food prices)**, **behavioural (waste and consumption)**, and **environmental (CO₂ emissions)** data, revealing how and where sustainability progress differs across UK regions between **2005 and 2023**.  

By combining multiple data sources into a single consistent **ESG-ready dataset**, this project enables unified environmental and socio-economic analysis for **policy evaluation**, **regional performance benchmarking**, and **strategic sustainability planning**.

---

## 🔄 Integration Workflow
**1. Combine All Yearly Waste Datasets (2005–2023)**  
Each annual file — representing local authority-level waste data — is transformed and standardised into a uniform structure.

**2. Data Cleaning and Unification**  
Using **Power Query** (Excel / Power BI) or **Python automation**, consistent transformation logic ensures comparable column names and measurement units.

**3. Folder-Based Automation**  
Raw files are stored in  
`ESG_Waste_Project/raw_data/`  
Each new file added is automatically processed during refresh.

**4. Output File Creation**  
Final dataset:  
`ESG_Waste_Project/processed_data/UK_Waste_Combined_2005_2023.csv`

**5. Seamless Updating**  
The dataset refreshes automatically whenever new reporting years are added.

---

## 📊 Analysis and Visualisation
After combining, the dataset can be integrated with:
- **Economic data** — *ONS: Food Price Index, AgriFood GVA*  
- **Environmental data** — *BEIS: Emissions & Waste CO₂e*  
- **Social indicators** — *Consumption patterns, Waste behaviour trends*  

This integration enables:
- Regional and national **waste-to-emission correlations**
- **Time-series comparisons** of sustainability progress
- **Power BI dashboards** visualising circular-economy performance across UK regions

---
 ## 🌍 Emissions and Waste (Environmental)
![alt text](visuals/P7_1_Waste.png)


![alt text](visuals/P7_2_Waste.png)
### Purpose
It connects key sustainability indicators — **emissions**, **waste**, and **regional performance** — to highlight trade-offs and progress towards national ESG goals.

---

### 🗺️ Main Dashboard Overview
The **Environmental Overview** page provides a UK-wide snapshot of total waste and emissions.

**Visual Components:**
- **Map of Local Authorities:**  
  Displays mapped CO₂e emissions and waste levels across all UK local authorities.  
  Users can hover over or select a location to explore detailed insights.

- **KPI Cards:**  
  - *Total Emissions (kt CO₂e)* – cumulative emissions across all regions.  
  - *Total Waste (M tonnes)* – total municipal waste generated.  
  - *Waste YoY %* – year-on-year change in waste levels.  
  - *Cumulative Waste (M tonnes)* – total accumulated waste since 2005.

- **Trend Chart:**  
  Dual-axis visual combining *Total Waste (tonnes)* and *Total Emissions (kt CO₂e)* to show long-term correlations and divergence patterns.

---

### 🧭 Tooltip — “Mapped Emissions in Local Authorities”
When hovering over a specific authority on the map, a **dynamic tooltip** appears showing:
- **Header:** Name of the selected local authority.  
- **KPIs:** Total emissions, total waste, and YoY waste change for that area.  
- **Top 3 Local Authorities:** Bar chart showing which councils have the **highest emissions nationally**, providing quick benchmarking context.

---
![alt text](visuals/P7_1_Authority.png)

### 🔍 Drill-Through Page — Local Authority Insight
Selecting an authority enables a **drill-through view** with a complete environmental profile:
- **KPIs shown:**
  - *Total Emissions (kt CO₂e)*
  - *Waste YoY %*
  - *Population (thousands)*
  - *Per Capita Emissions (t CO₂e per person)*
  - *Territorial Emissions (kt CO₂e)*

- **Visuals included:**
  - Horizontal bar chart of emissions over time (2005–2023).  
  - Two gauges comparing the authority’s waste and emissions to regional averages.  
  - Dynamic narrative at the bottom summarising performance:
    > “Between 2005 and 2023, waste decreased by X% while emissions changed by Y%.”

![alt text](visuals/P7_2_Authority.png)

---

**Data integration:**  
All datasets are standardised using Power Query automation and combined into a single ESG-ready model for long-term trend analysis.

---

### 📈 Key Insights Enabled
- Identify regions making the greatest progress in waste reduction.
- Explore the relationship between productivity and emissions intensity.
- Compare local authorities’ performance against regional or national averages.
- Track cumulative waste and emission trends for policy reporting.

---

🧩 *Compiled and designed by Irina Yadrikova — ESG Sustainability Project (2005–2023).*

# 🟩 ESG – Sustainability Index Dashboard  
**Tracking environmental sustainability performance for the UK (2005–2023)**  

This dashboard provides a consolidated view of how the UK’s environmental sustainability has evolved over time, using a custom **Sustainability Index** built from three core indicators:  

1. **Waste Reduction Performance (normalised 0–100)**  
2. **CO₂ Emissions Decline (normalised 0–100)**  
3. **Food Cost Resilience (CPIH, normalised and inverted: 0–100)**  

Each metric is converted to a **0–100 scale** to allow direct comparison and to build a meaningful combined index.

---

## 📊 1. Page Overview

### **Top KPI Cards**
| KPI | Description |
|-----|-------------|
| **Sustainability Index** | Combined environmental performance score (0–100). |
| **CO₂ Decline (0–100)** | Year’s CO₂ reduction strength relative to national min–max. |
| **CPIH (0–100, inverted)** | Food cost resilience: lower inflation = higher resilience. |
| **Waste Reduction (0–100)** | Annual change in waste generation relative to historical range. |

All KPIs update dynamically based on the user’s **year selection**.

---

## 📈 2. Multi-Indicator Trend Chart

The line and area chart visualises:

- Sustainability Index (blue line)  
- Waste Reduction (shaded purple area)  
- CO₂ Decline (grey line)  
- CPIH Resilience (dotted line)  

A **forecast section (2024–2030)** shows the expected trajectory if current patterns continue.

This chart enables users to:

- Understand long-term sustainability progress  
- Identify peaks/troughs and policy impact periods  
- Compare multiple environmental indicators over time  

---

## 🧮 3. Sustainability Index Formula

The index is the mean of three normalised indicators:

# 🟩 ESG – Sustainability Index Dashboard  
**Tracking environmental sustainability performance for the UK (2005–2023)**  

![alt text](visuals/P8_Sustainability_Index.png)

This dashboard provides a consolidated view of how the UK’s environmental sustainability has evolved over time, using a custom **Sustainability Index** built from three core indicators:  

1. **Waste Reduction Performance (normalised 0–100)**  
2. **CO₂ Emissions Decline (normalised 0–100)**  
3. **Food Cost Resilience (CPIH, normalised and inverted: 0–100)**  

Each metric is converted to a **0–100 scale** to allow direct comparison and to build a meaningful combined index.

---

## 📊 1. Page Overview

### **Top KPI Cards**
| KPI | Description |
|-----|-------------|
| **Sustainability Index** | Combined environmental performance score (0–100). |
| **CO₂ Decline (0–100)** | Year’s CO₂ reduction strength relative to national min–max. |
| **CPIH (0–100, inverted)** | Food cost resilience: lower inflation = higher resilience. |
| **Waste Reduction (0–100)** | Annual change in waste generation relative to historical range. |

All KPIs update dynamically based on the user’s **year selection**.

---

## 📈 2. Multi-Indicator Trend Chart

The line and area chart visualises:

- Sustainability Index (blue line)  
- Waste Reduction (shaded purple area)  
- CO₂ Decline (grey line)  
- CPIH Resilience (dotted line)  

A **forecast section (2024–2030)** shows the expected trajectory if current patterns continue.

This chart enables users to:

- Understand long-term sustainability progress  
- Identify peaks/troughs and policy impact periods  
- Compare multiple environmental indicators over time  

---

## 🧮 3. Sustainability Index Formula

The index is the mean of three normalised indicators:
![](<visuals/Sustainability Formular.png>)

---

## 🟦 4. Normalisation (0–100 Scale)

Every KPI uses min–max scaling:

```DAX
100 * DIVIDE( v - mn, mx - mn )

```
## 5 User Interactions
✔ Year Selector (Bottom) – click a year or drag over multiple years

✔ Reset Filters Button – restores the full period

✔ Dynamic KPIs – instantly update based on selection

✔ Forecast Toggle – 2024–2030 future projection area

✔ Source Line – clearly cites ONS, BEIS, DEFRA

---
## 6 User Interactions
✔ Year Selector (Bottom) – click a year or drag over multiple years

✔ Reset Filters Button – restores the full period

✔ Dynamic KPIs – instantly update based on selection

✔ Forecast Toggle – 2024–2030 future projection area

✔ Source Line – clearly cites ONS, BEIS, DEFRA

---
# ESG Dashboard – Waste & Emissions per Person and per Area**
**Local Authority Insight**


## Waste & Emissions per Person and per Area (Environmental)

### **Purpose**
Compares Local Authorities on:
- **Waste per person**
- **GHG emissions per person**
- **Waste per km²**
- **Emissions per km²**
- **Population density**

### **Main KPIs**
| KPI | Description |
|------|-------------|
| **Waste per Person (kg)** | Total waste / population |
| **Emissions per Person (kg CO₂e)** | GHG territorial emissions / population |
| **Waste per km² (tonnes)** | Total waste / LA area |
| **Emissions per km²** | GHG per km² |
| **Population Density** | Population / km² |

### **Visual Components**
- **Interactive map** of UK Local Authorities  
- **Drill-through** to Local Authority Insight page  
- **Top-20 highest/worst performers** for each KPI  
- **Comparison tooltip** showing 3 nearest Local Authorities

### **Advanced Metrics**
#### **Population Density**
---
```DAX
Population Density =
DIVIDE ( [Total Population], [LA_Area (km2)] )
```
### Data Sources: 
	•	ONS – Population, CPIH, food expenditure
	•	DEFRA – UK and Local Authority waste statistics
	•	BEIS – Territorial CO₂ emissions
	•	UK GHG Reports (2005–2023) – Local Authority emissions

---


## **📈 Features Across the Report**

✔ Time-series trends (2005–2023)

✔ Forecasting (2024–2030)

✔ Normalised index scoring

✔ Local Authority drill-through

✔ Dynamic narrative text

✔ Ranking & benchmark comparisons

✔ Mapping analysis

✔ Waste and emissions intensity metrics

✔ Population-weighted national averages

⸻

## 🎯 Summary

This ESG dashboard provides:
	•	A national-level sustainability index
	•	Person- and area-based environmental impact metrics
	•	Deep-dive comparisons for every Local Authority
	•	Automated data stories using DAX
	•	A complete environmental performance framework

The result is a professional, portfolio-ready ESG analysis suitable for:
	•	Sustainability teams
	•	Local Government
	•	Research
	•	Nonprofit environmental programmes
---
##  Steps to Recreate

###  Set up environment
- Install [VS Code](https://code.visualstudio.com/)  
- Install **Python** and libraries:
  ```bash
  pip install pandas openpyxl matplotlib
