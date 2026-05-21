# **Dark souls 1 Weapon attack Rating Calculator**

# **Python based calculator for computing weapon damage in Dark souls 1 based on player stats (Strength Dexterity, Faith, Intelligence)**

# 

# **Features:**

# **It combines base damage, scaling, weapon upgrades, elemental infusions and split damage types.**

# 

# **Implements stat soft caps with reduced scaling efficiency after level thresholds (40 and 60).**

# 

# **Unique and regular weapons upgrade levels are independent.**

# 

# **Web app that ranks the best weapons based on player stats.**

# 

# **Some weapons can not be infused or upgraded.**

# 

# **Ignores weapons that are not max level for realistic build options**

# 

# **Crystal infused weapons deal high damage but cannot be repaired once durability reaches zero, matching in-game mechanics.**

# 

# **Requirements:**

# **Python 3.8+**

# **streamlit**

# **pandas**

# **fastapi**

# **uvicorn**

# **sqlalchemy**



# **Installation:**

# **Clone repository: git clone**

# 

# **Navigate into project directory: cd ds1-calculator-1.1.0**

# 

# **Ensure ds1\_db sits in the database folder.**

# **Ensure infusions.json sits in the static\_data folder.**





# 

# **Run install of external libraries**

# **pip install -r requirements.txt**

# **Run the web app:**

# **streamlit run app/ds1\_game\_calculator.py**

# **Usage:**

# **Inside file: 'ds1\_calculator.py' run the webapp using "streamlit run app/ds1\_game\_calculator.py" in terminal**

# 

# **ds1\_game\_calculator.py reads from files inside the app folder(builders, models, data, engine)**

# 

# **The webapp will open up and ask for your build or stats:**

# 

# **Strength (0-99)**

# 

# **Dexterity (0-99)**

# 

# **Intelligence (0-99)**

# 

# **Faith (0-99)**

# 

# **Will display best weapon of choice and then the top 10 weapons to use based on your stats in the game.**

# 

# **Crystal weapons may seem too strong however weapons in game have durability that can be repaired if crystal infused, durability is lowered and cannot be repaired when durability hits 0 weapon is useless.**

# 

# **Project Structure:**

# **ds1\_game\_calculator.py: main script**

# 

# **ds1\_db: SQL Database used by the script**

# 

# **infusions.json: infusion data used by script**

# 

# **README.md: this file**

# 

# **Technical Challenges:**

# **Simulating Dark Souls stat scaling and soft caps**

# 

# **Handling split elemental damage calculations**

# 

# **Supporting unique and standard weapon upgrade paths**

# 

# **Dynamically ranking weapons based on build stats**

# 

# **Managing infusion compatibility restrictions**

# 

# **Future improvements**

# **Add LICENSE**

# 

# **Notes \& tips**

# 

# **Keep Infusion objects immutable or deepcopy them when assigning to a weapon to avoid shared-state bugs.**

# 

# 

# **Individually change all weapon scaling to perfectly match in-game code. Some weapons are inaccurate within 5% + or - for now scaling only changes based on hitting max level.**

# 

# **Fix infusions damage to perfectly match in-game code. Some weapons are inaccurate within 5% + or -**

# 

# **Quality weapons may be slightly over tuned at high levels due to generalized scaling formulas. Main reason to change all scaling changes individually.**

