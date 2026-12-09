
# ====================================================
# DASHBOARD MAKRO MANUAL - UPDATE DATA SHELTER
# DATA AS OF: 09 DECEMBER 2026
# ====================================================

MANUAL_DASHBOARD = {
    # --- TENAGA KERJA ---
    "NFP": {"actual": -6.0, "forecast": 92.0, "previous": 144.0, "date": "Nov-26"},
    "ADP Employment": {"actual": 76.0, "forecast": 80.0, "previous": 67.0, "date": "Nov-26"},
    "ISM Employment Index": {"actual": None, "forecast": None, "previous": None, "date": "Nov-26"},
    "Challenger Job Cuts": {"actual": 75.321, "forecast": None, "previous": 43.994, "date": "Nov-26"},
    "JOLTs Job Openings": {"actual": 7700.0, "forecast": None, "previous": 7525.0, "date": "Okt-26"},
    "Unemployment Rate": {"actual": 4.0, "forecast": 4.1, "previous": 4.1, "date": "Nov-26"},
    "Average Hourly Earnings": {"actual": 0.2, "forecast": 0.3, "previous": 0.4, "date": "Nov-26"},
    "Jobless Claims": {"actual": 181.0, "forecast": 190.0, "previous": 194.0, "date": "Dec-03-26"},

    # --- INFLASI ---
    "PPI (MoM)": {"actual": 0.3, "forecast": None, "previous": None, "date": "Okt-26"},
    "Core PPI (MoM)": {"actual": 0.3, "forecast": None, "previous": None, "date": "Okt-26"},
    "Core PCE": {"actual": None, "forecast": None, "previous": None, "date": "Latest unavailable"},

    # --- KOMPONEN PANGAN & PERUMAHAN ---
    "Food CPI (MoM)": {"actual": 0.5, "forecast": None, "previous": 0.0, "date": "Okt-26"},
    "Food at Home (MoM)": {"actual": 0.4, "forecast": None, "previous": -0.1, "date": "Okt-26"},
    "Food Away from Home (MoM)": {"actual": 0.5, "forecast": None, "previous": 0.2, "date": "Okt-26"},
    "CRB Foodstuffs": {"actual": None, "forecast": None, "previous": None, "date": "Discontinued-Jun-26"},
    "Zillow Rent Index (YoY)": {"actual": 2.9, "forecast": 3.0, "previous": 2.7, "date": "Okt-26"},
    "CPI Shelter (MoM)": {"actual": 0.3, "forecast": None, "previous": 0.4, "date": "Okt-26"},
    "CPI Shelter (YoY)": {"actual": None, "forecast": None, "previous": None, "date": "N/A"},
    "CPI Rent (MoM)": {"actual": 0.2, "forecast": None, "previous": 0.2, "date": "Okt-26"},
    "CPI OER (MoM)": {"actual": 0.3, "forecast": None, "previous": 0.3, "date": "Okt-26"},

    # --- PERTUMBUHAN & KONSUMEN ---
    "GDP": {"actual": 4.3, "forecast": 3.4, "previous": 2.2, "date": "Q3-26"},
    "Retail Sales": {"actual": 0.2, "forecast": None, "previous": 0.8, "date": "Okt-26"},
    "Consumer Confidence": {"actual": 103.3, "forecast": 92.4, "previous": 91.9, "date": "Nov-26"}
}


# ====================================================
# UPCOMING EVENTS - US ECONOMIC CALENDAR
# DATA AS OF: 09 DECEMBER 2026
# ====================================================

UPCOMING_EVENTS = [

    # --- FOMC DECEMBER 2026 ---
    {"title": "FOMC Interest Rate Decision", "date_utc": "2026-12-09 19:00:00", "forecast": 4.25, "previous": 4.00},
    {"title": "FOMC Press Conference", "date_utc": "2026-12-09 19:30:00", "forecast": None, "previous": None},

    # --- US CPI NOVEMBER 2026 ---
    {"title": "CPI (MoM)", "date_utc": "2026-12-10 13:30:00", "forecast": -0.1, "previous": 0.4},
    {"title": "Core CPI (MoM)", "date_utc": "2026-12-10 13:30:00", "forecast": 0.2, "previous": 0.3},
    {"title": "CPI (YoY)", "date_utc": "2026-12-10 13:30:00", "forecast": 3.7, "previous": 3.7},
    {"title": "Core CPI (YoY)", "date_utc": "2026-12-10 13:30:00", "forecast": 2.9, "previous": 2.6},

]
