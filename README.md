```markdown
# ETL Sales Data Project

## 📌 Overview
This project demonstrates a complete ETL (Extract, Transform, Load) pipeline for sales data using the Superstore Sales dataset. It showcases data processing, database management, and business intelligence visualization skills.

- **Extract**: Read data from CSV files using Python (Pandas)
- **Transform**: Clean data, handle missing values, create calculated columns (Revenue)
- **Load**: Store processed data into PostgreSQL database
- **Visualize**: Build interactive dashboards with Power BI

## 🛠️ Tech Stack
- **Python 3.13.5** with libraries:
  - `pandas` - Data manipulation
  - `sqlalchemy` - Database connection
  - `psycopg2-binary` - PostgreSQL driver
- **PostgreSQL** - Data warehouse
- **Power BI Desktop** - Dashboard and visualization
- **Jupyter Notebook** - Development environment

## 📊 ETL Process Flow

### 1️⃣ Extract
- Read the Superstore Sales dataset from a CSV file
- Load data into a Pandas DataFrame

### 2️⃣ Transform
- **Remove Duplicates**: Eliminate duplicate rows
- **Handle Missing Values**: Drop rows with null values
- **Add Calculated Column**: Create `Revenue = Quantity * Price`
- **Convert Data Types**: Transform `Date` column to proper datetime format

### 3️⃣ Load
- Connect to PostgreSQL database
- Create table `sales_clean` with appropriate schema
- Load cleaned data using `pandas.to_sql()` with chunking for performance

## 📁 Project Structure
```
etl_sales/
├── data/
│   └── sales.csv              # Raw data (not uploaded to GitHub)
├── notebooks/
│   └── etl_process.ipynb      # Complete ETL code
├── config/
│   └── db_config.py           # Database credentials (gitignored)
├── images/
│   └── dashboard.png          # Power BI dashboard screenshot
├── .gitignore                 # Files and folders to exclude
└── README.md                  # Project documentation
```

## 🚀 How to Run

### Prerequisites
1. Install **PostgreSQL** and create a database named `sales_db`
2. Install **Power BI Desktop** for visualization
3. Clone this repository

### Setup Instructions

1. **Install Python dependencies**:
   ```bash
   pip install pandas psycopg2-binary sqlalchemy jupyter openpyxl
   ```

2. **Configure database connection**:
   - Create `config/db_config.py` file (see example below)
   - Replace with your PostgreSQL credentials

   ```python
   # config/db_config.py
   DB_CONFIG = {
       'host': 'localhost',
       'port': 5432,
       'database': 'sales_db',
       'user': 'postgres',
       'password': 'your_password'
   }
   DATABASE_URL = f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
   ```

3. **Download the dataset**:
   - Download from [Superstore Sales Dataset on Kaggle](https://www.kaggle.com/datasets/divyjain28/superstore-sales)
   - Place `sample_-_superstore.csv` in the `data/` folder
   - Rename it to `sales.csv`

4. **Run the ETL pipeline**:
   - Open `notebooks/etl_process.ipynb` in Jupyter
   - Execute cells in order

5. **Build the dashboard**:
   - Open Power BI Desktop
   - Connect to PostgreSQL database
   - Import `sales_clean` table
   - Create visualizations

## 📈 Power BI Dashboard Features
The dashboard includes the following visualizations:
- **Key Metrics Cards**: Total Revenue, Total Orders, Unique Customers, Unique Products
- **Top 10 Products**: Bar chart showing best-selling products by revenue
- **Revenue Trend**: Line chart showing sales patterns over time
- **Customer Analysis**: Table with customer-level order and revenue data
- **Slicers**: Interactive filters for date range and product categories


## 🎯 Key Learnings
Through this project, I gained practical experience with:
- **Data Processing**: Using Pandas for data cleaning and transformation
- **Database Management**: Schema design and data loading with PostgreSQL
- **Workflow Automation**: Building repeatable ETL pipelines
- **Business Intelligence**: Creating professional dashboards for stakeholders
- **Version Control**: Managing code with Git and GitHub

## 📝 Future Improvements
- Automate ETL pipeline using Apache Airflow or cron jobs
- Add logging and error handling for production use
- Implement data validation and quality checks
- Build real-time dashboard using Power BI DirectQuery
- Containerize application with Docker

## 👤 Author
**Ngọc Trâm**
- GitHub: 
- LinkedIn: 

## 🙏 Acknowledgments
- Dataset provided by [Divy Jain on Kaggle](https://www.kaggle.com/datasets/divyjain28/superstore-sales)
- Inspired by real-world retail analytics use cases
```
