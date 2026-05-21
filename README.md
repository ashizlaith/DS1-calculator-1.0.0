# **Dark souls 1 Weapon attack Rating Calculator**

## **Python based calculator for computing weapon damage in Dark souls 1 based on player stats (Strength Dexterity, Faith, Intelligence)**

# 

# **Features:**

## **It combines base damage, scaling, weapon upgrades, elemental infusions and split damage types.**

# 

## **Implements stat soft caps with reduced scaling efficiency after level thresholds (40 and 60).**

# 

## **Unique and regular weapons upgrade levels are independent.**

# 

## **Web app that ranks the best weapons based on player stats.**

# 

## **Some weapons can not be infused or upgraded.**

# 

## **Ignores weapons that are not max level for realistic build options**

# 

## **Crystal infused weapons deal high damage but cannot be repaired once durability reaches zero, matching in-game mechanics.**

# 

# **Requirements:**

## **Python 3.8+**

## **streamlit**

## **pandas**

## **fastapi**

## **uvicorn**

## **sqlalchemy**

#

# **Installation:**
#
## **Clone repository: git clone**

# 

## **Navigate into project directory: cd ds1-calculator-1.1.0**

# 

## **Ensure ds1\_db sits in the database folder.**

## **Ensure infusions.json sits in the static\_data folder.**


## Create virtual environment:

```bash
python -m venv .venv
```

## Activate virtual environment:

## Windows

```bash
.venv\Scripts\activate
```

## Mac/Linux

```bash
source .venv/bin/activate
```
#

# 

# **Run install of external libraries in terminal**

```bash
pip install -r requirements.txt
```

Run Streamlit frontend APP:

```bash
streamlit run app/frontend/app.py
```

# **Manual Usage:**

### **Inside file: app/'ds1_game_calculator.py' run the webapp using "streamlit run app/ds1_game_calculator.py" in terminal after installing requirements**

# 

### **ds1\_game\_calculator.py reads from files inside the app folder(builders, models, data, engine)**

# 

### **The webapp will open up and ask for your build or stats:**

# 

### **Strength (0-99)**

# 

### **Dexterity (0-99)**

# 

### **Intelligence (0-99)**

# 

### **Faith (0-99)**

# 

## **Will display best weapon of choice and then the top 10 weapons to use based on your stats in the game.**

# 

### **Crystal weapons may seem too strong however weapons in game have durability that can be repaired if crystal infused, durability is lowered and cannot be repaired when durability hits 0 weapon is useless.**

# 

# **Project Structure:**
```bash
DS1-calculator 1.0.0/
│
├── app/
│   │   engine.py              # core damage system
│   │   models.py              # weapon/stats models
│   │   builders.py           # weapon/stat builders
│   │   data.py               # data loading logic
│   │   ds1_game_calculator.py       
│   │
│   └── __init__.py
│
├── database/
│   └── ds1.db
│
├── db/
│   │   database.py           # connection logic
│   └── migrations/
│       create_schema.py
│       seed_weapons.py
│
├── data/
│   ├── infusions.json
│
├── legacy/
│   └── cli.py
│
├── requirements.txt
├── README.md
└── .gitignore
```
# **Technical Challenges:**

### **Simulating Dark Souls stat scaling and soft caps**

# 

### **Handling split elemental damage calculations**

# 

### **Supporting unique and standard weapon upgrade paths**

# 

### **Dynamically ranking weapons based on build stats**

# 

### **Managing infusion compatibility restrictions**

# 

# **Future improvements**

# 

### **Notes \& tips**

# 

### **Keep Infusion objects immutable or deepcopy them when assigning to a weapon to avoid shared-state bugs.**

# 

### **Individually change all weapon scaling to perfectly match in-game code. Some weapons are inaccurate within 5% + or - for now scaling only changes based on hitting max level.**

# 

### **Fix infusions damage to perfectly match in-game code. Some weapons are inaccurate within 5% + or -**

# 

### **Quality weapons may be slightly over tuned at high levels due to generalized scaling formulas. Main reason to change all scaling changes individually.**

