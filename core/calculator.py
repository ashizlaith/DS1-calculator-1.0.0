from pathlib import Path

import json

base_dir = base_dir = Path(__file__).resolve().parent.parent
weapons_path = base_dir / "data" / "weapons.json"
infusions_path = base_dir / "data" / "infusions.json"

# ====================================
# Dark Souls 1 Weapon Damage Calculator
# ====================================

#damage multipliers based on scaling
class Scaling: 
    Multipliers = {
        "S": 1.41,
        "A": 1.1,
        "B": 0.9,
        "C": 0.74,
        "D": 0.49,
        "E": 0.24,
        None: 0.0
        }
    
#can be expanded in the future if needed, but these are the main ones in DS1
DAMAGE_TYPES = ["physical", "magic", "fire", "lightning"] 
scaling_upgrade = {
    "E": "D",
    "D": "C",
    "C": "B",
    "B": "A",
    "A": "S"
}
# infusions modify a weapons base damage and scaling based on infusion. ex: fire, magic, lightning
class Infusion:
    def __init__(self, name, base_multiplier=1.0, add_damage=None, scaling_override=None):
        self.name = name
        self.base_multiplier = base_multiplier
        self.add_damage = add_damage
        self.scaling_override = scaling_override
        self.infusion = None

# weapon types in DS1 are normal and unique - unique weapons have fixed damage and cannot be infused, while normal weapons can be upgraded and infused
class Weapon:

    def __init__(self, name, base_dmg, scaling, weapon_type, requirements=None):
        self.original_base_dmg = base_dmg.copy()
        self.original_scaling = scaling.copy()

        for dmg in DAMAGE_TYPES:
            base_dmg.setdefault(dmg, 0)

        self.name = name
        self.base_dmg =  base_dmg
        self.scaling = scaling
        self.weapon_type = weapon_type
        self.requirements = requirements
        self.upgrade_level = 0         
        self.infusion = None          
        self.apply_upgrades()
        self.original_base_dmg = self.base_dmg.copy()
        self.original_scaling = self.scaling.copy()

        # certain weapons in DS1 cannot be upgraded or infused, we will hardcode these as non-modifiable and set their max upgrade level to 0
        non_modifiable = {"Dark Hand", "Crystal Greatsword", "Crystal Knight Straight Sword"}
        self.non_modifiable = self.name in non_modifiable

        if self.non_modifiable:
            self.max_upgrade = 0

        elif weapon_type == "unique": 
            self.max_upgrade = 5

        else:
            self.max_upgrade = 15
    # damage for weapons when stats are not met are significantly reduced so we will just ignore them while stats are not met instead of trying to calculate the reduced damage
    def meets_requirements(self, stats):
        req = getattr(self, "requirements", None)
        if not req:
            return True

        return (
            stats.get("str", 0) >= req.get("str", 0) and
            stats.get("dex", 0) >= req.get("dex", 0) and
            stats.get("int", 0) >= req.get("int", 0) and
            stats.get("fth", 0) >= req.get("fth", 0)
        )


    def apply_upgrades(self):
        self.scaling = self.original_scaling.copy()
        self.base_dmg = self.original_base_dmg.copy()

        if not ((self.weapon_type == "unique" and self.upgrade_level <= 5) or self.upgrade_level >= 15):
            return
        
        for stat in self.scaling:
            self.scaling[stat] = scaling_upgrade.get(self.scaling[stat], self.scaling[stat])
                    
 
        multiplier = 1 + (self.upgrade_level * 0.05)

        for dmg_type in self.base_dmg:
            self.base_dmg[dmg_type] = round(self.base_dmg[dmg_type] * multiplier)
    

    def apply_infusions(self):
        if self.non_modifiable:
            return
        if self.weapon_type == "unique":
            return
        
        if not self.infusion:
            return
        '''copy is made to avoid modifying the original base damge of the weapon during calculations'''
        
        infused_damage = self.base_dmg.copy()


        for dmg_type in infused_damage:
            infused_damage[dmg_type] = round(
                infused_damage[dmg_type] * self.infusion.base_multiplier
        )

        if self.infusion.add_damage:
            if isinstance(self.infusion.add_damage, dict):
                for dmg_type, amount in self.infusion.add_damage.items():
                    infused_damage[dmg_type] += amount
            else:
                infused_damage["physical"] += self.infusion.add_damage

        self.base_dmg = infused_damage

        if self.infusion.scaling_override:
            for stat, grade in self.infusion.scaling_override.items():
                if grade is not None:
                    self.scaling[stat] = grade


    def upgrade(self, level=1):
        self.upgrade_level += level
        self.apply_upgrades()   


    def get_damage(self, stats):
        if not self.scaling:
            return {"physical": sum(self.base_dmg.values())}

        def scaling_bonus(stat, grade):
            if not grade:
                return 0
            return soft_cap(stat) * Scaling.Multipliers[grade]

        str_bonus = scaling_bonus(stats.get("str", 0), self.scaling.get("str"))
        dex_bonus = scaling_bonus(stats.get("dex", 0), self.scaling.get("dex"))
        int_bonus = scaling_bonus(stats.get("int", 0), self.scaling.get("int"))
        fth_bonus = scaling_bonus(stats.get("fth", 0), self.scaling.get("fth"))

        dmg = {}

        for dmg_type, base in self.base_dmg.items():

            if dmg_type == "physical":
                bonus = str_bonus + dex_bonus
            elif dmg_type == "magic":
                bonus = int_bonus
            elif dmg_type == "lightning":
                bonus = fth_bonus
            else:
                bonus = 0

            scale_factor = 1 + (bonus / 63)
            dmg[dmg_type] = round(base * scale_factor)

        return dmg

    def reset(self):
        self.base_dmg = self.original_base_dmg.copy()
        self.scaling = self.original_scaling.copy()
        self.upgrade_level = 0
        self.infusion = None

def soft_cap(stat):
    if stat <= 40:
        return stat
    elif stat <= 60:
        return 40 + (stat - 40) * 0.5
    else:
        return 50 + (stat - 60) * 0.20


def calculate_top_weapons(weapons, stats, infusions_dict):

    scored_weapons = []

    for weapon in weapons:
        weapon.reset()

        if not weapon.meets_requirements(stats):
            continue

        # ======================
        # UNIQUE WEAPONS
        # ======================
        if weapon.weapon_type == "unique":
            weapon.reset()
            weapon.infusion = None
            weapon.upgrade_level = weapon.max_upgrade
            weapon.apply_upgrades()

            dmg = weapon.get_damage(stats)
            total_dmg = sum(dmg.values())

            scored_weapons.append({
                "weapon": weapon.name,
                "upgrade": weapon.max_upgrade,
                "infusion": "none",
                "total_damage": total_dmg
            })

            continue


        # ======================
        # NORMAL WEAPONS NO INFUSION
        # ======================
        weapon.reset()
        weapon.upgrade_level = weapon.max_upgrade
        weapon.apply_upgrades()

        dmg = weapon.get_damage(stats)
        total_dmg = sum(dmg.values())

        scored_weapons.append({
                "weapon": weapon.name,
                "upgrade": weapon.max_upgrade,
                "infusion": "none",
                "total_damage": total_dmg
            })


        # ======================
        # NORMAL WEAPONS WITH INFUSION
        # ======================
        for infusion_name, infusion_obj in infusions_dict.items():

                weapon.reset()
                weapon.upgrade_level = weapon.max_upgrade
                weapon.apply_upgrades()

                weapon.infusion = infusion_obj

                weapon.apply_infusions()

                dmg = weapon.get_damage(stats)

                total_dmg = sum(dmg.values())

                scored_weapons.append({
                    "weapon": weapon.name,
                    "upgrade": weapon.max_upgrade,
                    "infusion": infusion_name,
                    "total_damage": total_dmg
                })

    scored_weapons.sort(key=lambda x: x["total_damage"], reverse=True)
    return scored_weapons[:10]

with open(weapons_path, "r") as f:
    raw_weapons = json.load(f)



def load_infusions():
    with open(infusions_path, "r") as f:
        raw_infusions = json.load(f)

    infusions_dict = {}

    for infusion in raw_infusions:
        infusions_obj = Infusion(
            name=infusion["name"],
            base_multiplier=infusion.get("base_multiplier", 1.0),
            add_damage=infusion.get("add_damage"),
            scaling_override=infusion.get("scaling_override")
        )

        infusions_dict[infusion["name"]] = infusions_obj

    return infusions_dict

def load_weapons():
    with open(weapons_path, "r") as f:
        raw_weapons = json.load(f)

    weapons_list = [
        Weapon(
            name=w["name"],
            base_dmg=w["base_dmg"],
            scaling=w["scaling"],
            weapon_type=w["weapon_type"],
            requirements=w.get("requirements", {})
        )
        for w in raw_weapons
    ]

    return weapons_list

