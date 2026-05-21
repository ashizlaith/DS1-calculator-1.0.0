import streamlit as st
import pandas as pd

from builders import build_weapons, build_infusions
import engine as e
from data import load_weapons_from_db, load_infusions

# ==================
# App Config
# ==================
st.set_page_config(page_title="DS1 AR Calculator", layout="wide")

st.title("⚔️ Dark Souls 1 AR Calculator")
st.write("Find the best weapon based on your stats")

# ==================
# Inputs
# ==================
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

# ==================
# Data loading
# ==================
weapon_rows = load_weapons_from_db()
infusion_rows = load_infusions()

weapons = build_weapons(weapon_rows)
infusions = build_infusions(infusion_rows)

# ==================
# Safety checks
# ==================
if not weapons:
    st.error("No weapons loaded from database.")
    st.stop()

if not infusions:
    st.error("No infusions loaded from JSON.")
    st.stop()

# ==================
# Engine execution
# ==================
top_weapons = e.calculate_top_weapons(weapons, stats, infusions)

if not top_weapons:
    st.warning("No valid weapon calculations returned.")
    st.stop()

# ==================
# Display
# ==================
df = pd.DataFrame(top_weapons)

df = df.sort_values(by="total_damage", ascending=False).reset_index(drop=True)
df.insert(0, "Rank", range(1, len(df) + 1))
df = df.set_index("Rank")

st.success(f"🏆 Best Weapon: {df.iloc[0]['weapon']}")

st.subheader("Top 10 Weapons")
st.dataframe(df.head(10), use_container_width=True)