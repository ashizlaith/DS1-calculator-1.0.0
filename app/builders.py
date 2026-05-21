from models import  Weapon, Infusion

def build_weapons(rows):
    return [
        Weapon(
            name=row[1],
            base_dmg={
                "physical": row[3],
                "magic": row[4],
                "fire": row[5],
                "lightning": row[6]
            },
            scaling={
                "str": row[7],
                "dex": row[8],
                "int": row[9],
                "fth": row[10]
            },
            weapon_type=row[2],
            requirements={
                "str": row[11],
                "dex": row[12],
                "int": row[13],
                "fth": row[14]
            }
        )
        for row in rows
    ]

# ============================================================


def build_infusions(raw_infusions):
    return {
        i["name"]: Infusion(
            name=i["name"],
            base_multiplier=i.get("base_multiplier", 1.0),
            add_damage=i.get("add_damage"),
            scaling_override=i.get("scaling_override")
        )
        for i in raw_infusions
    }