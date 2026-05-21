

def calculate_top_weapons(weapons, stats, infusions_dict):

    scored_weapons = []

    for weapon in weapons:
        weapon.reset()

        if not weapon.meets_requirements(stats):
            continue

        # ==============
        # UNIQUE WEAPONS
        # ==============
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
        # ==========================
        # NORMAL WEAPONS NO INFUSION
        # ==========================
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

        # ============================
        # NORMAL WEAPONS WITH INFUSION
        # ============================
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