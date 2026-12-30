"""UrbanFit Fitness Centre Management - Group Project (code skeleton)
Run from the folder that contains data/:   python3 urbanfit_project.py
Packages: pandas, matplotlib, scikit-learn   (csv and sqlite3 come with Python)

Business goal : clean the fitness centre's membership data, answer the manager's 5 questions and give 3 decisions.
Method        : DETECT in SQL -> FIX in pandas -> VERIFY in SQL.
Final check   : Python total = SQL total = pandas total   (the raw membership total is different - find out why)

How to use this file:
  - Each TODO only names the PROCESS. The details (names, rules, values) come day by day in UrbanFit_Agenda.txt.
  - Write your code under each TODO, run it, and be able to explain every line. Everything else is a comment.
"""

# TODO 1: Imports - bring in everything this project needs (files, database, data tables, charts and machine learning).
# --- files and folders (standard library) ---
import os          
import csv         
import sqlite3     
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import (accuracy_score, confusion_matrix,mean_absolute_error, r2_score)
from pathlib import Path




# TODO 2: Setup - create a setup process so the program always runs from this file's folder with clean output folders and fresh databases. Never edit the original CSV files.

BASE_DIR = Path(__file__).resolve().parent


DATA_DIR = BASE_DIR / "data"
CLEAN_DIR = BASE_DIR / "clean"
CHARTS_DIR = BASE_DIR / "charts"
OUTPUT_DIR = BASE_DIR / "output"
DATABASE_DIR = OUTPUT_DIR / "database"

# Create folders
for folder in [CLEAN_DIR, CHARTS_DIR, OUTPUT_DIR, DATABASE_DIR]:
    os.makedirs(folder, exist_ok=True)

DB_PATH = DATABASE_DIR / "urbanfit.db"
RAW_DB_PATH = DATABASE_DIR / "raw_urbanfit.db"

for db in [DB_PATH, RAW_DB_PATH]:
    if db.exists():
        db.unlink()



print("Project setup completed!")

# # ======================================================================
# # DAY 1 - IT Foundation + Python
# # ======================================================================

# # %%
# # ---- d1_files (IT Foundation) ----
# # Manager's 5 questions:
# #   1) How much revenue does the fitness centre generate, and which membership categories contribute the most?
# #   2) Which membership plans are approaching their listed capacity?
# #   3) During which months and weekdays are membership registrations highest?
# #   4) Who are the most active members, and how do customers pay?
# #   5) What are the main complaints and suggestions in member feedback?
# TODO 3: Create code for the data folder check process (see what files we received).
# In class (by hand): copy data/ to a backup folder and make it read-only; open memberships.csv in Excel:
# sort, filter, SUM(total_amount), and pivot payment_mode. Look for the 4 problems by eye.
expected_files = ["members.csv","plans.csv","memberships.csv","feedback.csv"]
if DATA_DIR.exists():
    print("Data folder found!")
    for file in expected_files:
        file_path = DATA_DIR / file
        if file_path.exists():
            print(file, " Found")
        else:
            print(file, " Missing")
else:
    print("Data folder not found!")
files = os.listdir(DATA_DIR)
sorted_files = sorted(files)
for file in sorted_files:
    print(file)




# %%
# ---- d1_basics (Python) ----
# TODO 4: Create variables for one UrbanFit membership process and print one sentence about it.
# Everything below comes from the CSV files - nothing is typed by hand.
members = pd.read_csv(DATA_DIR / "members.csv")
plans = pd.read_csv(DATA_DIR / "plans.csv")
memberships = pd.read_csv(DATA_DIR / "memberships.csv")
member = memberships.iloc[0]
name = members.loc[members["member_id"] == member["member_id"], "name"].iloc[0]
plan = plans.loc[plans["plan_id"] == member["plan_id"]].iloc[0]
plan_name = plan["plan_name"]
monthly_fee = int(plan["monthly_fee"])
duration_months = int(member["duration_months"])
trainer_included = plan["trainer_included"]
subtotal = monthly_fee * duration_months
print(
    f"{name} selected {plan_name} for {duration_months} months. "
    f"Monthly fee: Rs.{monthly_fee}. "
    f"Trainer included: {trainer_included}. "
    f"Subtotal: Rs.{subtotal}"
)
print("==============================================")






# %%
# ---- d1_decisions (if / for / while) ----
# TODO 5: Create code for the membership category classification process (if / elif / else).
# Rule from the data: PL01-PL05 Basic, PL06-PL10 Standard, PL11-PL15 Premium, PL16-PL20 Personal Training.
# We classify every plan in plans.csv with the rule, then check our answer against the category column.
plans = pd.read_csv(DATA_DIR / "plans.csv")
for _, row in plans.iterrows():
    plan_id = row["plan_id"]
    if plan_id in ["PL01", "PL02", "PL03", "PL04", "PL05"]:
        calculated_category = "Basic"
    elif plan_id in ["PL06", "PL07", "PL08", "PL09", "PL10"]:
        calculated_category = "Standard"
    elif plan_id in ["PL11", "PL12", "PL13", "PL14", "PL15"]:
        calculated_category = "Premium"
    elif plan_id in ["PL16", "PL17", "PL18", "PL19", "PL20"]:
        calculated_category = "Personal Training"   
    else:
        calculated_category = "Other"
    actual_category = row["category"]
    if calculated_category == actual_category:
        result = "Correct"
    else:
        result = "Mismatch"
    print(plan_id, calculated_category, actual_category, result)
print("==============================================")




# TODO 6: Create a loop for the membership plan capacity checking process. Identify plans approaching their listed capacity.
plans = pd.read_csv(DATA_DIR / "plans.csv")
plans_near_capacity = 0
for _, row in plans.iterrows():
    plan_name = row["plan_name"]
    active_members = row["active_members"]
    max_capacity = row["max_capacity"]
    utilisation = (active_members / max_capacity) * 100
    if utilisation >= 80:
        plans_near_capacity += 1
        print(f"{plan_name} - {utilisation:.2f}% capacity used")
print("Total plans nearing capacity:", plans_near_capacity)
# print("==============================================")





# %%
# ---- d1_collections (list, tuple, dict, set) ----
# TODO 7: Create a list, a tuple, a dictionary and a set for the membership collection process, plus one list comprehension. Print the results.
membership_cart = [("Basic Plan 1", 1000),("Standard Plan 1", 1500),("Premium Plan 1", 2000)]
plan_prices = {"Basic Plan 1": 1000,"Standard Plan 1": 1500,"Premium Plan 1": 2000}
categories = {"Basic","Standard","Premium","Personal Training"}
high_value_plans = [plan for plan, price in plan_prices.items()if price >= 1500]

print("Membership Cart:", membership_cart)
print("Plan Prices:", plan_prices)
print("Categories:", categories)
print("High Value Plans:", high_value_plans)




# # %%
# # ---- d1_function ----
#  TODO 8: Create a function for the membership amount calculation process.

def calculate_membership_total(unit_price, duration_months):
    total_amount = unit_price * duration_months
    return total_amount
total = calculate_membership_total(1500, 6)
print("Membership Total Amount: Rs.", total)





# # %%
# # ---- d1_csv (files, try/except) : the FIRST of the three totals ----
# # TODO 9: Create code for the missing memberships file safety process (try / except, the program must not crash).
try:
    memberships = pd.read_csv(DATA_DIR / "memberships_2024.csv")
    print("Membership file loaded successfully!")
except FileNotFoundError:
    print("Warning: memberships_2024.csv file not found!")




# # TODO 10: Create code for the first total process (read the CSV file and add up the membership money - the Python total).
memberships = pd.read_csv(DATA_DIR / "memberships.csv")
python_total = 0
seen_ids = set()
for _, row in memberships.iterrows():
    membership_id = row["membership_id"]
    if membership_id not in seen_ids:
        python_total += row["total_amount"]
        seen_ids.add(membership_id)
print("Python Total: Rs.", python_total)

# ======================================================================
# DAY 2 - Privacy + SQL on the RAW data (create tables, 4 detective queries)
# ======================================================================



# %%
# ---- d2_privacy (IT Foundation) ----
# TODO 11: Create a function for the phone number masking process.

def mask_phone(phone):
    phone = str(phone)
    return "X" * (len(phone) - 4) + phone[-4:]
print(mask_phone(564864864864))





# %%
# ---- d2_tables (RDBMS) : CREATE TABLE, then load the CSV files ----
# TODO 12: Create the tables for the raw database process and load the CSV files into them.
raw_conn = sqlite3.connect(RAW_DB_PATH)
raw_conn.execute("PRAGMA foreign_keys = ON")

raw_conn.execute("""
CREATE TABLE members (
    member_id TEXT PRIMARY KEY,
    name TEXT,
    phone TEXT,
    age INTEGER,
    area TEXT,
    gender TEXT,
    registration_date TEXT
)
""")

raw_conn.execute("""
CREATE TABLE plans (
    plan_id TEXT PRIMARY KEY,
    plan_name TEXT,
    category TEXT,
    monthly_fee REAL,
    max_capacity INTEGER,
    active_members INTEGER,
    trainer_included TEXT
)
""")

raw_conn.execute("""
CREATE TABLE memberships (
    membership_id TEXT,
    invoice_id TEXT,
    purchase_date TEXT,
    member_id TEXT,
    plan_id TEXT,
    duration_months INTEGER,
    unit_price REAL,
    total_amount REAL,
    payment_mode TEXT,
    FOREIGN KEY (member_id) REFERENCES members(member_id),
    FOREIGN KEY (plan_id) REFERENCES plans(plan_id)
)
""")

raw_conn.execute("""
CREATE TABLE feedback (
    feedback_id TEXT PRIMARY KEY,
    member_id TEXT,
    rating INTEGER,
    feedback_text TEXT,
    FOREIGN KEY (member_id) REFERENCES members(member_id)
)
""")

members_df = pd.read_csv(
    DATA_DIR / "members.csv",
    dtype={"member_id": str, "phone": str}
)

plans_df = pd.read_csv(
    DATA_DIR / "plans.csv",
    dtype={"plan_id": str}
)

memberships_df = pd.read_csv(
    DATA_DIR / "memberships.csv",
    dtype={ 
        "membership_id": str,
        "invoice_id": str,
        "member_id": str,
        "plan_id": str
    }
)

feedback_df = pd.read_csv(
    DATA_DIR / "feedback.csv",
    dtype={
        "feedback_id": str,
        "member_id": str
    }
)
members_df.to_sql("members", raw_conn, if_exists="append", index=False)
plans_df.to_sql("plans", raw_conn, if_exists="append", index=False)
memberships_df.to_sql("memberships", raw_conn, if_exists="append", index=False)
feedback_df.to_sql("feedback", raw_conn, if_exists="append", index=False)
raw_conn.commit()
for table in ["members", "plans", "memberships", "feedback"]:
    count = pd.read_sql_query(
        f"SELECT COUNT(*) AS total FROM {table}",
        raw_conn)
    print(f"{table}: {count.iloc[0]['total']} records")
raw_conn.close()
print("Raw database created successfully!")





# TODO 13: Create a function for the run a query and show the result process.
raw_conn = sqlite3.connect(RAW_DB_PATH)
def q(title, sql, db=raw_conn):
    print(title)
    result = pd.read_sql(sql, db)
    print(result.head())
    return result
q("members table","SELECT * FROM members LIMIT 5")





# %%
# ---- d2_look : SELECT, WHERE, ORDER BY, LIMIT ----
# TODO 14: Create queries for the first look at the data process and identify the incorrect membership duration and missing member ages.

query = "SELECT * FROM memberships LIMIT 10"
q("Membership table",query)
query = "SELECT membership_id, duration_months, unit_price, total_amount FROM memberships WHERE total_amount != unit_price * duration_months;"
q("Filter Wrong duration",query)
query = "SELECT COUNT(*) as Counts FROM members WHERE age IS NULL"
q("Count rows contains missing age",query)



# %%
# ---- d2_group : aggregates, GROUP BY ----
# TODO 15: Create queries for the membership summary numbers process and identify inconsistent payment mode spellings.
query = "SELECT COUNT(*) AS memberships, SUM(total_amount) AS revenue, ROUND(AVG(total_amount), 2) AS average FROM memberships;"
q("Summary Numbers",query)

query = "SELECT payment_mode, COUNT(*) AS memberships FROM memberships GROUP BY payment_mode ORDER BY payment_mode;"
q("Identify inconsistent payment mode spellings",query)



# %%
# ---- d2_join : JOIN ----
# TODO 16: Create a query for the revenue by membership category process.

query = "SELECT p.category AS category, SUM(m.total_amount) AS revenue \
FROM memberships AS m JOIN plans AS p ON m.plan_id = p.plan_id GROUP BY p.category ORDER BY revenue DESC; "
q("Revenue by Membership category",query)





# %%
# ---- d2_detect : the duplicate detective ----
# TODO 17: Create a query for the duplicate membership ID check process.

query = "SELECT membership_id, COUNT(*) AS duplicate_count FROM memberships GROUP BY membership_id HAVING COUNT(*) > 1"
q("Duplicate membership ID check.",query)


# ======================================================================
# DAY 3 - pandas cleaning, EDA, SQL proof, the 4 charts
# ======================================================================

# %%
# ---- d3_load (EDA) ----
# TODO 18: Create code for the load and explore the data process (pandas).

members = pd.read_csv(DATA_DIR / "members.csv", dtype={"phone": str})
plans = pd.read_csv(DATA_DIR / "plans.csv")
memberships = pd.read_csv(DATA_DIR / "memberships.csv")
feedback = pd.read_csv(DATA_DIR / "feedback.csv")

print("Members:", members.shape)
print(members.head())
print("Plans:", plans.shape)
print(plans.head())
print("Memberships:", memberships.shape)
print(memberships.head())
print("Feedback:", feedback.shape)
print(feedback.head())

print("Missing Values:")
print(members.isnull().sum())

print("Duplicate Membership IDs:")
print(memberships["membership_id"].duplicated().sum())

print("\nPayment Mode:")
print(memberships["payment_mode"].value_counts())

print("\nSummary Statistics:")
print(memberships[["duration_months", "unit_price", "total_amount"]].describe())






# %%
# ---- d3_clean (EDA) : FIX the 4 problems ----
# TODO 19: Create code for the data cleaning process, save the cleaned CSV files and get the second total (the pandas total).

memberships = memberships.drop_duplicates(subset="membership_id",keep="first")

memberships["payment_mode"] = (memberships["payment_mode"].str.strip().str.upper().replace({"UPI": "UPI", "CARD": "Card", "CASH": "Cash"}))
wrong = memberships["total_amount"] != (memberships["unit_price"] * memberships["duration_months"])
memberships.loc[wrong, "duration_months"] = (memberships.loc[wrong, "total_amount"] /memberships.loc[wrong, "unit_price"])
memberships["duration_months"] = memberships["duration_months"].astype(int)

members["age"] = members["age"].fillna(members["age"].median()).astype(int)

members["phone"] = members["phone"].apply(mask_phone)
pandas_total = memberships["total_amount"].sum()

print("Pandas Total: Rs.", pandas_total)
print("Remaining Membership Rows:", len(memberships))
members.to_csv(CLEAN_DIR / "members.csv", index=False)
plans.to_csv(CLEAN_DIR / "plans.csv", index=False)
memberships.to_csv(CLEAN_DIR / "memberships.csv", index=False)
feedback.to_csv(CLEAN_DIR / "feedback.csv", index=False)
print("Cleaned files saved successfully!")





# %%
# ---- d3_merge (EDA) ----
# TODO 20: Create code for the one ready table process (merge the tables and add the helper columns).
before_merge = len(memberships)
full = memberships.merge(plans[["plan_id","plan_name","category","monthly_fee","trainer_included"]],on="plan_id",how="left")
full = full.merge(members[["member_id","name","age","area","gender"]],on="member_id",how="left")
after_merge = len(full)

print("Rows Before Merge:", before_merge)
print("Rows After Merge:", after_merge)

full["purchase_date"] = pd.to_datetime(full["purchase_date"])
full["month"] = full["purchase_date"].dt.month
full["weekday"] = full["purchase_date"].dt.day_name()
full["weekend"] = (full["weekday"].isin(["Saturday", "Sunday"])).astype(int)
full["digital"] = (full["payment_mode"].isin(["UPI", "Card"])).astype(int)





# %%
# ---- d3_database (RDBMS) : a table with STRICT rules, then VERIFY ----
# TODO 21: Create the tables for the clean database with strict rules and load the cleaned data.
conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript("""
DROP TABLE IF EXISTS feedback;
DROP TABLE IF EXISTS memberships;
DROP TABLE IF EXISTS plans;
DROP TABLE IF EXISTS members;

CREATE TABLE members (
    member_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    age INTEGER NOT NULL CHECK(age BETWEEN 1 AND 100),
    area TEXT NOT NULL,
    gender TEXT NOT NULL,
    registration_date TEXT NOT NULL
);

CREATE TABLE plans (
    plan_id TEXT PRIMARY KEY,
    plan_name TEXT NOT NULL,
    category TEXT NOT NULL,
    monthly_fee REAL NOT NULL CHECK(monthly_fee > 0),
    max_capacity INTEGER NOT NULL CHECK(max_capacity > 0),
    active_members INTEGER NOT NULL CHECK(active_members >= 0),
    trainer_included TEXT NOT NULL
);

CREATE TABLE memberships (
    membership_id TEXT PRIMARY KEY,
    invoice_id TEXT NOT NULL,
    purchase_date TEXT NOT NULL,
    member_id INTEGER NOT NULL,
    plan_id INTEGER NOT NULL,
    duration_months INTEGER NOT NULL
        CHECK(duration_months BETWEEN 1 AND 24),
    unit_price REAL NOT NULL CHECK(unit_price > 0),
    total_amount REAL NOT NULL CHECK(total_amount > 0),
    payment_mode TEXT NOT NULL
        CHECK(payment_mode IN ('UPI', 'Card', 'Cash')),

    FOREIGN KEY (member_id) REFERENCES members(member_id),
    FOREIGN KEY (plan_id) REFERENCES plans(plan_id)
);

CREATE TABLE feedback (
    feedback_id TEXT PRIMARY KEY,
    member_id INTEGER NOT NULL,
    rating INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
    feedback_text TEXT NOT NULL,
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);
""")


members.to_sql("members", conn, if_exists="append", index=False)
plans.to_sql("plans", conn, if_exists="append", index=False)
memberships.to_sql("memberships", conn, if_exists="append", index=False)
feedback.to_sql("feedback", conn, if_exists="append", index=False)
print("Clean database created successfully!")



# TODO 22: Create queries for the verify in SQL process and get the third total (the SQL total).

query = " SELECT membership_id, COUNT(*) AS duplicate_count FROM memberships GROUP BY membership_id HAVING COUNT(*) > 1; "
duplicate_check = q("Duplicate Membership ID Check", query, db=conn)

query = " SELECT payment_mode, COUNT(*) AS memberships FROM memberships GROUP BY payment_mode ORDER BY payment_mode; "
payment_check = q("Payment Mode Check", query, db=conn)

query = " SELECT * FROM members WHERE age IS NULL; "
missing_age_check = q("Missing Age Check", query, db=conn)

query = " SELECT membership_id, unit_price, duration_months, total_amount FROM memberships WHERE ROUND(total_amount, 2) != ROUND(unit_price * duration_months, 2);"
amount_check = q("Total Amount Verification", query, db=conn)

query = "SELECT SUM(total_amount) AS revenue,COUNT(*) AS memberships FROM memberships;"
sql_total = q("SQL Total", query, db=conn)



# THE CHECK THAT MATTERS: three tools, one number.
# TODO 23: Create code for the three totals check process (Python = SQL = pandas).
sql_revenue = sql_total.loc[0, "revenue"]

print("Python Total :", python_total)
print("Pandas Total :", pandas_total)
print("SQL Total :", sql_revenue)

if python_total == pandas_total == sql_revenue:
    print("All three totals agree!")
    
else:
    print("Totals do not agree")



# %%
# ---- d3_charts (Data Viz) : the 4 charts ----
# # TODO 24: Create the chart colours for the project.
BLUE = "#2a78d6"
ORANGE = "#eb6834"



# TODO 25: Create a chart for the revenue by membership category process.
by_category = full.groupby("category")["total_amount"].sum().sort_values()
plt.figure(figsize=(10, 6))
plt.barh(by_category.index, by_category.values, color=BLUE)
print(by_category)
plt.title("Revenue by Membership Category")
plt.xlabel("Revenue")
plt.ylabel("Membership Category")
plt.tight_layout()
plt.savefig(CHARTS_DIR/"fig1_category.png")
# plt.show()



# # TODO 26: Create a chart for the revenue by month process.
memberships["purchase_date"] = pd.to_datetime(memberships["purchase_date"])
memberships["month"] = memberships["purchase_date"].dt.month
by_month = memberships.groupby("month")["total_amount"].sum()
by_month = by_month.reindex(range(1, 13), fill_value=0)
plt.figure(figsize=(8, 5))

plt.plot(by_month.index, by_month.values, marker="o")
plt.title("Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs)")

plt.xticks(range(1, 13))
plt.savefig(CHARTS_DIR/"fig2_month.png")
# plt.show()

# TODO 27: Create a chart for the invoices by weekday process.
weekday_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
by_day = (full.groupby("weekday")["invoice_id"].nunique().reindex(weekday_order, fill_value=0))

print("Invoices by Day:")
print(by_day)

colors = [BLUE if day in weekday_order[:5] else ORANGE for day in by_day.index]
plt.figure(figsize=(9, 5))
plt.bar(by_day.index,by_day.values,color=colors)

plt.title("Invoices by Day of the Week")
plt.xlabel("Weekday")
plt.ylabel("Invoice Count")

plt.tight_layout()
plt.savefig(CHARTS_DIR / "fig3_weekday.png", dpi=150)
# plt.show()




# TODO 28: Create a chart for the payment mode share process.
pay = memberships.groupby("payment_mode")["invoice_id"].nunique()
pay = pay.reindex(["UPI", "Cash", "Card"], fill_value=0)

plt.figure(figsize=(7, 7))
plt.pie(pay.values,labels=pay.index,autopct="%1.1f%%")

plt.title("Payment Mode Share of Invoices")
plt.savefig(CHARTS_DIR/"fig4_payment.png")
# plt.show()



# %%
# ---- d3_insights (EDA) : the numbers for the manager's memo ----
# TODO 29: Create code for the insights for the manager process (pandas) and print the key figures.

category_revenue = (full.groupby("category")["total_amount"].sum().sort_values(ascending=False))
top_category = category_revenue.idxmax()

print("Category Revenue:")
print(category_revenue)

print("Top Category:", top_category)
plan_capacity = plans[["plan_name", "category", "active_members", "max_capacity"]].copy()
plan_capacity["utilisation_pct"] = (plan_capacity["active_members"]/ plan_capacity["max_capacity"]) * 100
high_capacity_plans = plan_capacity[plan_capacity["utilisation_pct"] >= 80]

print("Plan Capacity:")
print(plan_capacity)
print("High Capacity Plans:")
print(high_capacity_plans)

total_invoices = full["invoice_id"].nunique()
weekend_invoices = full.loc[full["weekend"] == 1, "invoice_id"].nunique()
weekend_share = weekend_invoices / total_invoices
digital_invoices = full.loc[full["digital"] == 1, "invoice_id"].nunique()

digital_share = digital_invoices / total_invoices

print("Invoice Analysis:")
print("Total Invoices:", total_invoices)
print("Weekend Invoices:", weekend_invoices)
print("Weekend Share:", round(weekend_share * 100, 2), "%")

print("Digital Invoices:", digital_invoices)
print("Digital Share:", round(digital_share * 100, 2), "%")


member_activity = (
    memberships.groupby("member_id")
    .agg(invoice_count=("invoice_id", "nunique"),total_spent=("total_amount", "sum"))
    .sort_values(by=["invoice_count", "total_spent"],ascending=[False, False])
)

print("Member Activity:")
print(member_activity)


print("Actual Feedback Comments:")

for index, row in feedback.iterrows():
    print(row["rating"],"-",row["feedback_text"])

comments = feedback["feedback_text"].fillna("").str.lower()
low_rating_count = feedback["rating"].isin([1, 2]).sum()
low_rating_share = (low_rating_count / len(feedback))

keywords = {
    "equipment": r"equipment|treadmill|machine",
    "crowding_waiting": r"crowd|crowded|waiting|wait|queue",
    "fees": r"fee|expensive|price|cost",
    "trainers": r"trainer|training|instructor",
    "facilities": r"facility|facilities|locker|changing room|washroom"
}
feedback_counts = {}

for category, pattern in keywords.items():
    feedback_counts[category] = comments.str.contains(pattern,case=False,regex=True,na=False).sum()

feedback_summary = pd.DataFrame({"category": list(feedback_counts.keys()),"mention_count": list(feedback_counts.values())})
print("Low Rating Count:", low_rating_count)
print("Total Feedback:", len(feedback))
print("Low Rating Share:",round(low_rating_share * 100, 2),"%")

print("feedback summary")
print(feedback_summary)



# ======================================================================
# DAY 4 - Machine learning (three models on the ready table) + first GenAI prompts
# ======================================================================

# %%
# ---- d4_regression (AIML) : predict the invoice amount ----
# TODO 30: Create a model for the invoice amount prediction process using invoice-level data. Compare its mean absolute error with the average-guess error.

memberships["purchase_date"] = pd.to_datetime(memberships["purchase_date"])
memberships["weekend"] = (memberships["purchase_date"].dt.dayofweek >= 5).astype(int)
memberships["digital"] = (memberships["payment_mode"].isin(["UPI", "Card"])).astype(int)
invoice_df = memberships.merge(members[["member_id", "age"]],on="member_id",how="left")
invoice_data = invoice_df.groupby("invoice_id").agg(plan_lines=("membership_id", "count"),age=("age", "first"),\
weekend=("weekend", "first"),invoice_amount=("total_amount", "sum"),digital=("digital", "first")).reset_index()
X = invoice_data[["plan_lines", "age", "weekend"]]
y = invoice_data["invoice_amount"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.25,random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)
r2 = r2_score(y_test, pred)
error = mean_absolute_error(y_test, pred)
guess = mean_absolute_error(y_test,[y_train.mean()] * len(y_test))

print("R2 Score:", r2)
print("Model MAE: ", error)
print("Average Guess MAE: ", guess)





# %%
# ---- d4_classification (AIML) : cash or digital? ----
# TODO 31: Create a model for the cash or digital payment prediction process. Compare its accuracy with the majority-class baseline and display the confusion matrix.


X = invoice_data[["age", "invoice_amount", "plan_lines"]]
y = invoice_data["digital"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.25,random_state=42)
tree = DecisionTreeClassifier(max_depth=3,random_state=42)
tree.fit(X_train, y_train)
pred = tree.predict(X_test)
acc = accuracy_score(y_test, pred)
baseline_class = y_test.mode()[0]
baseline = accuracy_score(y_test,[baseline_class] * len(y_test))
cm = confusion_matrix(y_test,pred,labels=[0, 1])

print("Decision Tree Accuracy:", acc)
print("Baseline Accuracy:", baseline)

print("Confusion Matrix:")
print(cm)






# %%
# ---- d4_clustering (AIML) : member groups ----
# TODO 32: Create a model for the member grouping process using invoice activity and total spending. Identify the three member segments and summarize their activity.

people = memberships.groupby("member_id").agg(invoices=("invoice_id", "nunique"),spent=("total_amount", "sum")).reset_index()
X = people[["invoices", "spent"]]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3,random_state=42,n_init=10)
people["group"] = kmeans.fit_predict(X_scaled)
group_spending = people.groupby("group")["spent"].mean()
ordered_groups = group_spending.sort_values().index.tolist()
segment_names = {
    ordered_groups[0]: "Occasional",
    ordered_groups[1]: "Regular",
    ordered_groups[2]: "Frequent / High-spend"
}

people["segment"] = people["group"].map(segment_names)
segments = people.groupby("segment").agg(customers=("member_id", "count"),avg_invoices=("invoices", "mean"),avg_spent=("spent", "mean"))
segment_order = ["Occasional","Regular","Frequent / High-spend"]
segments = segments.reindex(segment_order).reset_index()

print("People Table:")
print(people)

print("Segment Summary:")
print(segments)



# %%
# ---- d4_results (AIML) : one table for the manager ----
# TODO 33: Create a table for the machine-learning results summary process. Compare prediction models with their baselines and explain why K-Means has no prediction baseline.
results = pd.DataFrame([
    {"model": "Linear Regression","result": f"R2 = {r2:.3f}, MAE = {error:.2f}","plain_guess": f"Average-guess MAE = {guess:.2f}"},
    {"model": "Decision Tree","result": f"Accuracy = {acc:.3f}","plain_guess": f"Majority-class baseline = {baseline:.3f}"},
    {"model": "K-Means","result": "Creates 3 member segments","plain_guess": "Not applicable"}
])
print(results)





# %%
# ---- d4_genai (GenAI) : zero-shot and few-shot feedback analysis ----
# TODO 34: Create the prompt-building and AI-response processes. Prepare zero-shot and few-shot prompts to analyse member feedback, display the AI answers and start the prompt log.

def build_prompt(role, task, context, data, output_format, limits):
    prompt = f"ROLE:{role}TASK:{task}CONTEXT:{context}DATA:{data}FORMAT:{output_format}LIMITS:{limits}"
    return prompt.strip()
USE_API = False
def ask_ai(prompt, sample_reply=""):
    if USE_API:
        from openai import OpenAI
        client = OpenAI()
        response = client.chat.completions.create(model="gpt-4o-mini",messages=[{"role": "user", "content": prompt}])
        return response.choices[0].message.content
    else: 
        print(prompt)
        return sample_reply
safe_feedback = feedback["feedback_text"].fillna("").astype(str)
safe_feedback = safe_feedback.str.replace(r"\b\d{10}\b", "[PHONE]", regex=True)

print(safe_feedback)
feedback_data = safe_feedback.tolist()

prompt_zero_shot = build_prompt(
    role="You are a gym customer feedback analyst.",
    task="Identify complaint themes and count their mentions.",
    context="This feedback is collected from UrbanFit gym members.",
    data=safe_feedback.to_string(index=False),
    output_format="Return complaint themes and their mention counts.",
    limits="Do not include member names or phone numbers. Do not invent counts."
)
complaints1="""
Complaint Themes and Mention Counts:

1. Equipment availability and waiting time : 2
2. Cleanliness and maintenance              : 2
3. Membership fees and pricing              : 2
4. Payment issues                           : 2
5. Class availability and scheduling        : 2
6. Facility issues (AC and water dispenser) : 2
7. Membership renewal delays                : 1
8. Weekend opening hours                    : 1
9. Trainer scheduling difficulties          : 1
10. Gym overcrowding                        : 1

Total Feedback Statements : 24
Total Complaint Mentions  : 16
Positive Feedback         : 8
Distinct Complaint Themes : 10
"""
zero_shot_reply = ask_ai(prompt_zero_shot,sample_reply=complaints1)

few_shot_data = """
Example 1:
Feedback: Treadmill is not wkorking properly.
Theme: Equipment

Example 2:
Feedback: Monthly fees are too expensive.
Theme: Fees

Actual Feedback:
""" + safe_feedback.to_string(index=False)
prompt_few_shot = build_prompt(
    role="You are a gym customer feedback analyst.",
    task="Identify complaint themes and count their mentions.",
    context="This feedback is collected from UrbanFit gym members.",
    data=few_shot_data,
    output_format="Return complaint themes and their mention counts.",
    limits="Do not include member names or phone numbers. Do not invent counts."
)
complaints2="""
Complaint Themes and Mention Counts:

Equipment: 2
Cleanliness: 2
Fees: 2
Payment: 2
Classes: 2
Facilities: 2
Membership Renewal: 1
Opening Hours: 1
Trainer Scheduling: 1
Crowding: 1

Total Complaint Mentions: 16
"""
few_shot_reply = ask_ai(prompt_few_shot,sample_reply=complaints2)
prompt_log = []

prompt_log.append({
    "approach": "zero-shot",
    "prompt": prompt_zero_shot,
    "quality_score": 7,
    "mistakes": "May miss some complaint themes.",
    "improvements": "Provide examples and clearer instructions."
})

prompt_log.append({
    "approach": "few-shot",
    "prompt": prompt_few_shot,
    "quality_score": 8,
    "mistakes": "May misclassify unclear feedback.",
    "improvements": "Add more representative examples."
})

print("ZERO-SHOT REPLY:")
print(zero_shot_reply)

print("FEW-SHOT REPLY:")
print(few_shot_reply)

print("PROMPT LOG:")
print(pd.DataFrame(prompt_log))

# ======================================================================
# DAY 5 - GenAI, check the AI and deliver
# ======================================================================

# %%
# ---- d5_model_review (AIML) ----
# TODO 35: Review the three models trained on Day 4: Linear Regression, Decision Tree and K-Means.
#          Compare regression error with the average-guess error and tree accuracy with the majority baseline.
#          Review the confusion matrix and explain its four values.
#          Review the Occasional, Regular and Frequent / High-spend groups in segments.
#          Explain what each model predicts or    identifies and why K-Means has no prediction baseline.

results = pd.DataFrame([
    {
        "Model": "Linear Regression",
        "Result": f"R2: {r2:.2f}, MAE: Rs {error:.2f}",
        "Baseline / Comparison": f"Average Guess MAE: Rs {guess:.2f}"
    },
    {
        "Model": "Decision Tree",
        "Result": f"Accuracy: {acc:.2%}",
        "Baseline / Comparison": f"Majority Class Baseline: {baseline:.2%}"
    },
    {
        "Model": "K-Means",
        "Result": "3 Member Segments",
        "Baseline / Comparison": "Not Applicable - No prediction target"
    }])

print("MODEL RESULTS COMPARISON")
print(results.to_string(index=False))
print("DECISION TREE - CONFUSION MATRIX")

confusion = pd.DataFrame(cm,index=["Actual Cash", "Actual Digital"],columns=["Predicted Cash", "Predicted Digital"])
print(confusion)
print("K-MEANS - MEMBER SEGMENT SUMMARY")
print(segments.to_string(index=False))
print("MEMBER SEGMENT EXPLANATION")
for _, row in segments.iterrows():
    print(f"{row['segment']}: "f"Customers = {row['customers']}, "f"Average Invoices = {row['avg_invoices']:.2f}, "f"Average Spending = Rs {row['avg_spent']:.2f}")



# %%
# ---- d5_feedback_check (GenAI) : verify the AI's feedback analysis ----
# TODO 36: Review the AI-generated member feedback summary and compare its statements with
#          the actual feedback.csv data.
#          Compare AI-generated complaint categories and counts with the actual data.
#          Calculate the share of unhappy reviews (ratings 1 or 2) and verify the number of feedback
#          records mentioning equipment, crowding / waiting, fees, trainers and facilities.
#          Keep the verified results in feedback_summary and compare them with the AI's response.
#          Check the case-study references: 32% of feedback ratings are 1-2 stars, equipment is
#          mentioned 6 times and crowding / waiting 3 times.
#          The AI may claim incorrect numbers (for example, 80% unhappy or 12 crowding mentions).
#          Record incorrect statements in the prompt log. Use verified data, not AI-generated numbers,
#          in the management memo.

print("ZERO-SHOT AI FEEDBACK ANSWER")
print(zero_shot_reply)

print("FEW-SHOT AI FEEDBACK ANSWER")
print(few_shot_reply)

rating_col = "rating"
comment_col = "feedback_text"
unhappy = feedback[feedback[rating_col].isin([1, 2])]

unhappy_pct = round(len(unhappy) / len(feedback) * 100, 2)
comments = feedback[comment_col].fillna("").astype(str)
equipment = comments.str.contains(r"equipment", case=False, na=False).sum()
crowding = comments.str.contains(r"crowd|waiting|wait", case=False, na=False).sum()
fees = comments.str.contains(r"fee|fees|price|pricing|cost", case=False, na=False).sum()
trainers = comments.str.contains(r"trainer|training", case=False, na=False).sum()
facilities = comments.str.contains(r"facilit|facility", case=False, na=False).sum()
feedback_summary = {
    "unhappy_percentage": unhappy_pct,
    "equipment": equipment,
    "crowding_waiting": crowding,
    "fees": fees,
    "trainers": trainers,
    "facilities": facilities
}

print("VERIFIED FEEDBACK SUMMARY")
for key, value in feedback_summary.items():
    print(f"{key}: {value}")
print("CASE STUDY REFERENCE CHECK")

print("Unhappy feedback:", unhappy_pct, "% | Expected: 32%")
print("Equipment mentions:", equipment, "| Expected: 6")
print("Crowding / Waiting:", crowding, "| Expected: 3")








# %%
# ---- d5_prompt_log (GenAI) ----
# TODO 37: Complete the prompt log.
#          Review the zero-shot and few-shot prompts from Day 4.
#          Record every attempt with the prompt, approach, quality score (1-5), mistakes and improvements.
#          Compare whether two examples improved consistency and accuracy.
#          Include the AI verification results and note incorrect numbers or unsupported statements.
#          Keep at least four prompt attempts in the prompt log.

verification_prompt = build_prompt(
    role="Data analyst",
    task="Verify AI feedback answers with actual data",
    context="UrbanFit feedback analysis",
    data=feedback_summary,
    output_format="Compare AI claims with actual values",
    limits="Use only verified data. Do not invent numbers."
)
verfy="""
Verification result

Unhappy Percentage:
AI: 32%
Actual: 68%
Status: MISMATCH

Equipment:
AI: 4
Actual: 3
Status: MISMATCH

Crowding / Waiting:
AI: 2
Actual: 2
Status: MATCH

Fees:
AI: 2
Actual: 2
Status: MATCH

Trainers:
AI: 4
Actual: 1
Status: MISMATCH

Facilities:
AI: 1
Actual: 4
Status: MISMATCH
"""
verification_reply = ask_ai(verification_prompt,sample_reply=verfy)

print("VERIFICATION ANSWER")
print(verification_reply)

prompt_log.append({
    "approach": "Verification",
    "prompt": verification_prompt,
    "quality_score": 5,
    "mistakes": "AI may provide incorrect numbers",
    "improvements": "Verify using actual feedback data"
})

print("COMPLETE PROMPT LOG")
print(pd.DataFrame(prompt_log).to_string(index=False))

with open("output/prompt_log.txt", "w", encoding="utf-8") as f:
    f.write(pd.DataFrame(prompt_log).to_string(index=False))

print("Prompt log saved successfully")





# %%
# ---- d5_member_reply (GenAI) : reply to member feedback ----
# TODO 38: Select a feedback record related to crowded evening hours.
#          Build prompt_reply using the six-part prompt formula to generate a polite and helpful
#          response from the fitness Centre manager.
#          Keep the AI-generated response in reply.
#          Check that the response is polite, practical and relevant, does not exceed three lines,
#          and does not make promises the fitness Centre cannot keep.
#          Record the prompt and the quality of the response in the prompt log.

crowding_feedback = feedback[feedback["feedback_text"].str.contains(r"crowd|wait", case=False, na=False)]

selected_feedback = crowding_feedback.iloc[0]

original_feedback = selected_feedback["feedback_text"]

print("ORIGINAL FEEDBACK:")
print(original_feedback)

prompt_reply = build_prompt(
    role="Fitness Centre Manager",
    task="Write a polite reply to the member's complaint",
    context="UrbanFit Fitness Centre",
    data=original_feedback,
    output_format="A polite reply in maximum 3 lines",
    limits="Acknowledge the concern, give a practical response, do not make false promises or include personal data."
)
member_reply="""
make false promises or include personal data.
Thank you for sharing your concern. We understand that Saturday mornings can be overcrowded and may affect your workout experience.
We will review peak-hour gym usage and explore ways to improve equipment availability and manage crowding.
We appreciate your patience and feedback!
"""
reply = ask_ai(prompt_reply,sample_reply=member_reply)

print("AI GENERATED REPLY:")
print(reply)

prompt_log.append({
    "approach": "Member Response",
    "prompt": prompt_reply,
    "quality_score": 5,
    "mistakes": "May give generic suggestions",
    "improvements": "Use the actual complaint and avoid false promises"
})

print("PROMPT LOG")
print(pd.DataFrame(prompt_log).to_string(index=False))




# %%
# ---- d5_monthly_summary (GenAI) : monthly performance summary ----
# TODO 39: Use verified results from the cleaned data.
#          Include the best revenue month, the highest-revenue membership category and verified total revenue.
#          Build prompt_monthly using the six-part prompt formula and ask the AI to prepare a short
#          summary for the fitness Centre manager.
#          Keep the AI-generated response in monthly_summary.
#          Verify every number against the cleaned data, correct any errors and record the prompt
#          and its quality score in the prompt log.

monthly_revenue = (full.groupby("month")["total_amount"].sum().sort_values(ascending=False))

best_month = monthly_revenue.index[0]
best_month_revenue = monthly_revenue.iloc[0]

top_category = category_revenue.idxmax()
top_category_revenue = category_revenue.max()

total_revenue = full["total_amount"].sum()
monthly_data = {
    "Best Month": str(best_month),
    "Monthly Revenue": best_month_revenue,
    "Top Category": top_category,
    "Category Revenue": top_category_revenue,
    "Total Revenue": total_revenue
}

print("VERIFIED MONTHLY DATA")
print(monthly_data)

prompt_monthly = build_prompt(
    role="UrbanFit Fitness Centre Manager Assistant",
    task="Write a short monthly performance summary",
    context="UrbanFit Fitness Centre business performance",
    data=monthly_data,
    output_format="One short paragraph",
    limits="Use only the supplied verified figures. Do not invent numbers."
)
perf="""
UrbanFit Fitness Centre achieved its best performance in November (Month 11), generating a monthly revenue of RS.9,91,000. 
Personal Training was the top-performing category, contributing RS.24,08,900 in revenue. 
The overall total revenue reached RS.68,55,900, reflecting the centre's business performance across all categories.
"""
monthly_summary = ask_ai(prompt_monthly,sample_reply=perf)
print("MONTHLY PERFORMANCE SUMMARY")
print(monthly_summary)

prompt_log.append({
    "approach": "Monthly Summary",
    "prompt": prompt_monthly,
    "quality_score": 5,
    "mistakes": "AI may generate unsupported figures",
    "improvements": "Use only verified monthly and category revenue"
})

prompt_log_df = pd.DataFrame(prompt_log)

with open("output/prompt_log.txt", "w", encoding="utf-8") as f:
    f.write(prompt_log_df.to_string(index=False))

print("Prompt log saved successfully")






# %%
# ---- d5_memo (Final delivery) ----
# TODO 40: Declare memo and prepare a one-page management memo in output/owner_memo.txt.
#          Include the verified revenue total and the three decisions with supporting findings:
#   Decision 1 - REVIEW MEMBERSHIP CAPACITY:
#       Five Premium plan variants are at or above 80% of listed capacity.
#       Recommend reviewing trainer availability and class capacity before increasing enrolments.
#   Decision 2 - PLAN FOR PEAK PERIODS:
#       November Rs 991,000; October Rs 817,200; February Rs 722,100.
#       Weekend invoices account for 27% of all invoices.
#       Personal Training is the highest-revenue category, contributing Rs 2,408,900.
#       Recommend planning trainer availability and member campaigns around peak periods
#       while retaining the higher-value Personal Training offering.
#   Decision 3 - IMPROVE MEMBER EXPERIENCE:
#       Equipment-related complaints are mentioned 6 times and crowding / waiting 3 times.
#       Recommend prioritizing equipment maintenance and peak-hour crowd management.
#          Include one honest statement about the limitations of the ML models and the small synthetic dataset.
#          Use only verified figures from the cleaned data. Communicate decisions, not technical code.
#          Save the memo in the output folder and print it.

cleaned_records = len(memberships)
invoice_count = full["invoice_id"].nunique()
feedback_count = len(feedback)

trusted_revenue = pandas_total

raw_data = pd.read_csv(DATA_DIR / "memberships.csv")
raw_records = len(raw_data)
raw_revenue = raw_data["total_amount"].sum()

premium_high_capacity = high_capacity_plans[high_capacity_plans["category"] == "Premium"]
premium_capacity_count = len(premium_high_capacity)

top_months = monthly_revenue.head(3)

top_category = category_revenue.idxmax()
top_category_revenue = category_revenue.max()

equipment_count = feedback_summary["equipment"]
crowding_count = feedback_summary["crowding_waiting"]

month_details = ""

for month, amount in top_months.items():
    month_name = pd.Timestamp(year=2000, month=int(month), day=1).strftime("%B")
    month_details += (f"{month_name}: Rs {amount:,.0f}\n")

memo = f"""
URBANFIT FITNESS CENTRE
MANAGEMENT MEMO

Subject: Revenue, Capacity and Member Experience Review

REVENUE SUMMARY

The verified revenue from cleaned data is
Rs {trusted_revenue:,.0f}.

The cleaned dataset contains {cleaned_records} membership
records and {invoice_count} distinct invoices.

The original raw dataset contained {raw_records} membership
records with a revenue total of Rs {raw_revenue:,.0f}.
After data cleaning and duplicate removal, the trusted
revenue is Rs {trusted_revenue:,.0f}.

1. REVIEW MEMBERSHIP CAPACITY

{premium_capacity_count} Premium plan variants have reached
or exceeded 80% of their listed capacity.

Management should review trainer availability and class
capacity before increasing enrolments.

2. PLAN FOR PEAK PERIODS

Top three revenue months:

{month_details}
Weekend invoices account for {weekend_share:.2%}
of all invoices.

{top_category} is the highest-revenue category,
contributing Rs {top_category_revenue:,.0f}.

Management should plan campaigns and trainer availability
around peak periods while retaining the higher-value
membership offering.

3. IMPROVE MEMBER EXPERIENCE

Equipment-related mentions: {equipment_count}

Crowding / Waiting mentions: {crowding_count}

Management should prioritise equipment maintenance
and improve crowd management during peak hours.

Note: The case-study reference expects 3 crowding mentions,
but the actual cleaned feedback data contains
{crowding_count} matching records.

DATA LIMITATIONS

This analysis uses a small synthetic dataset containing
{invoice_count} invoices and {feedback_count} feedback records.

The machine-learning results may change with additional
training data. Therefore, they should be treated as
indicators rather than guaranteed predictions.

Prepared using verified cleaned data.
"""
memo_path = OUTPUT_DIR / "owner_memo.txt"

with open(memo_path, "w", encoding="utf-8") as file:
    file.write(memo)

print(memo)
print("Memo saved successfully:", memo_path)










# TODO 41: Final check.
#          Confirm that the following deliverables are available:
#   1. Original and cleaned CSV files.
#   2. Raw and clean SQLite databases.
#   3. SQL queries and cleaning log.
#   4. All four chart files in charts/.
#   5. Machine learning results and the segments summary.
#   6. Prompt log with at least four attempts and AI verification.
#   7. Feedback summary and member response.
#   8. Monthly performance summary.
#   9. One-page management memo in output/.
#   10. Presentation slides.
#          Review all three management decisions and make sure every memo number matches verified data.
#          Prepare the team presentation and live demo. Every team member should explain their contribution
#          and one important finding.


files_to_check = {
    "clean/members.csv": CLEAN_DIR / "members.csv",
    "clean/plans.csv": CLEAN_DIR / "plans.csv",
    "clean/memberships.csv": CLEAN_DIR / "memberships.csv",
    "clean/feedback.csv": CLEAN_DIR / "feedback.csv",

    "Raw database": RAW_DB_PATH,
    "Clean database": DB_PATH,

    "charts/fig1_category.png": CHARTS_DIR / "fig1_category.png",
    "charts/fig2_month.png": CHARTS_DIR / "fig2_month.png",
    "charts/fig3_weekday.png": CHARTS_DIR / "fig3_weekday.png",
    "charts/fig4_payment.png": CHARTS_DIR / "fig4_payment.png",

    "output/owner_memo.txt": OUTPUT_DIR / "owner_memo.txt",
    "output/prompt_log.txt": OUTPUT_DIR / "prompt_log.txt"
}

for name, path in files_to_check.items():
    if os.path.exists(path):
        print(name, ": DONE")
    else:
        print(name, ": MISSING")
ready_items = {
    "Machine Learning Results": "results" in globals() and not results.empty,
    "Member Segments": "segments" in globals() and not segments.empty,
    "Verified Feedback Summary": "feedback_summary" in globals() and bool(feedback_summary),
    "Member Response": "reply" in globals() and bool(str(reply).strip()),
    "Monthly Summary": "monthly_summary" in globals() and bool(str(monthly_summary).strip()),
    "Prompt Log - Minimum 4 Attempts": "prompt_log" in globals() and len(prompt_log) >= 4
}

for name, ready in ready_items.items():
    print(name, ":", "DONE" if ready else "MISSING")



# HOW TO DEPORT THE MODEL USING API 
# TO CREATE API FOR THE MODEL IMPORT PICKLE
# Before deploying check the inputs for data validation
import pickle
pickle_out=open("classifier.pkl","wb")
pickle.dump(model,pickle_out)
print("model saved successfully")



# ============================================================================
# END OF PROJECT
# ============================================================================