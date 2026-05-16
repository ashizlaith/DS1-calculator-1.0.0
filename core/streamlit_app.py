from pathlib import Path

import streamlit as st
import pandas as pd
import calculator as c

# Add the current script directory to Python path
BASE_DIR = Path(__file__).resolve().parent.parent

weapons_path = BASE_DIR / "data" / "weapons.json"
infusions_path = BASE_DIR / "data" / "infusions.json"



# =============================
# App Config
# =============================
st.set_page_config(page_title="DS1 AR Calculator", layout="wide")

st.title("⚔️ Dark Souls 1 AR Calculator")
st.write("Find the best weapon based on your stats")

# =============================
# Inputs
# =============================
col1, col2 = st.columns(2)

with col1:
    strength = st.number_input("Strength", 1, 99, 10)
    intelligence = st.number_input("Intelligence", 1, 99, 10)

with col2:
    dexterity = st.number_input("Dexterity", 1, 99, 10)
    faith = st.number_input("Faith", 1, 99, 10)

stats = {
    "str": strength,
    "dex": dexterity,
    "int": intelligence,
    "fth": faith
}

# =============================
# Functionality
# =============================
weapons = c.load_weapons()
infusions = c.load_infusions()


if not weapons:
    st.error("No weapons loaded. Check your JSON or loader function.")
    st.stop()

if not infusions:
    st.error("No infusions loaded. Check your JSON or loader function.")
    st.stop()

top_weapons = c.calculate_top_weapons(weapons, stats, infusions)

if not top_weapons:
    st.warning("No valid weapon calculations returned.")
    st.stop()

# =============================
# DataFrame Processing
# =============================
df = pd.DataFrame(top_weapons)

# sort by damage
df = df.sort_values(by="total_damage", ascending=False).reset_index(drop=True)

# create rank column
df.insert(0, "Rank", range(1, len(df) + 1))

# set Rank as index to REMOVE left index column completely
df = df.set_index("Rank")

# =============================
# Results
# =============================
best_weapon = df.iloc[0]["weapon"]

st.success(f"🏆 Best Weapon: {best_weapon}")

st.subheader("Top 10 Weapons")
st.dataframe(df.head(10), use_container_width=True)