import random
import time
import sys
import json
import os

# ============================================================
# HACKER SIMULATOR v2.0 — Master Python Conditions
# ============================================================
# Every mechanic here teaches you a different condition pattern.
# Read the comments. Hack the code. Break it. Rebuild it.
# ============================================================

SAVE_FILE = "save.json"

def slow_print(text, delay=0.03):
    """Print text character by character like a terminal."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def banner():
    slow_print("""
    ╔══════════════════════════════════════════╗
    ║       H A C K E R   S I M  v2.0         ║
    ║     "The best way to learn is to do."    ║
    ║                      — Paul Graham       ║
    ╚══════════════════════════════════════════╝
    """, 0.01)


TOOLS_SHOP = {
    "keylogger":    {"price": 30, "skill_req": 2, "desc": "Capture keystrokes remotely"},
    "sql_injector": {"price": 50, "skill_req": 3, "desc": "Automate SQL injection attacks"},
    "rootkit":      {"price": 80, "skill_req": 5, "desc": "Deep system access toolkit"},
    "zero_day":     {"price": 200, "skill_req": 8, "desc": "Unpatchable exploit — the holy grail"},
    "vpn":          {"price": 20, "skill_req": 1, "desc": "Hide your IP address"},
    "proxy_chain":  {"price": 40, "skill_req": 3, "desc": "Add a proxy layer (stackable x3)"},
}

MISSIONS = [
    {
        "id": "wifi_crack",
        "name": "Crack Neighbor's WiFi",
        "difficulty": 1,
        "reward_btc": 15,
        "reward_rep": 5,
        "reward_skill": 1,
        "requires_tool": None,
        "min_skill": 1,
        "detection_risk": 0.1,
        "repeatable": False,
        "unlock_after": None,
    },
    {
        "id": "sql_inject",
        "name": "SQL Inject a Startup",
        "difficulty": 3,
        "reward_btc": 40,
        "reward_rep": 15,
        "reward_skill": 1,
        "requires_tool": "sql_injector",
        "min_skill": 3,
        "detection_risk": 0.3,
        "repeatable": False,
        "unlock_after": "wifi_crack",
    },
    {
        "id": "corp_breach",
        "name": "Breach MegaCorp Servers",
        "difficulty": 5,
        "reward_btc": 100,
        "reward_rep": 30,
        "reward_skill": 2,
        "requires_tool": "rootkit",
        "min_skill": 5,
        "detection_risk": 0.5,
        "repeatable": False,
        "unlock_after": "sql_inject",
    },
    {
        "id": "gov_hack",
        "name": "Hack Government Database",
        "difficulty": 8,
        "reward_btc": 300,
        "reward_rep": 50,
        "reward_skill": 2,
        "requires_tool": "zero_day",
        "min_skill": 7,
        "detection_risk": 0.7,
        "repeatable": False,
        "unlock_after": "corp_breach",
    },
    {
        "id": "whistleblow",
        "name": "Expose Corporate Corruption",
        "difficulty": 6,
        "reward_btc": 10,
        "reward_rep": 60,
        "reward_skill": 2,
        "requires_tool": "rootkit",
        "min_skill": 5,
        "detection_risk": 0.4,
        "repeatable": False,
        "unlock_after": None,
    },
    # --- REPEATABLE SIDE JOBS: grind BTC anytime ---
    {
        "id": "freelance",
        "name": "Freelance Bug Bounty",
        "difficulty": 2,
        "reward_btc": 20,
        "reward_rep": 3,
        "reward_skill": 0,
        "requires_tool": None,
        "min_skill": 2,
        "detection_risk": 0.05,
        "repeatable": True,
        "unlock_after": None,
    },
    {
        "id": "darknet_gig",
        "name": "Darknet Data Scrape",
        "difficulty": 4,
        "reward_btc": 45,
        "reward_rep": -5,
        "reward_skill": 0,
        "requires_tool": "keylogger",
        "min_skill": 3,
        "detection_risk": 0.25,
        "repeatable": True,
        "unlock_after": None,
    },
    {
        "id": "crypto_heist",
        "name": "Crypto Wallet Heist",
        "difficulty": 6,
        "reward_btc": 120,
        "reward_rep": -15,
        "reward_skill": 1,
        "requires_tool": "rootkit",
        "min_skill": 5,
        "detection_risk": 0.45,
        "repeatable": True,
        "unlock_after": None,
    },
]


# ============================================================
# PATTERN 1: Class with __init__ — Player as an object, not a global dict
# ============================================================
class Player:
    def __init__(self, name="", skill=1, reputation=0, bitcoin=50):
        self.name = name
        self.skill = skill          # 1-10
        self.reputation = reputation  # -100 to 100
        self.bitcoin = bitcoin       # currency
        self.tools = []              # owned tools
        self.completed = []          # completed missions
        self.heat = 0                # 0-100 (replaces binary detected)
        self.vpn_active = False
        self.proxy_chain = 0         # 0-3 layers
        self.turn = 0

    # --- PROPERTY with condition: computed state from heat level ---
    @property
    def status(self):
        if self.heat >= 80:
            return "WANTED"
        elif self.heat >= 50:
            return "SUSPECT"
        elif self.heat >= 20:
            return "NOTICED"
        else:
            return "GHOST"

    @property
    def is_protected(self):
        return self.vpn_active or self.proxy_chain >= 2

    def to_dict(self):
        return {
            "name": self.name, "skill": self.skill,
            "reputation": self.reputation, "bitcoin": self.bitcoin,
            "tools": self.tools, "completed": self.completed,
            "heat": self.heat, "vpn_active": self.vpn_active,
            "proxy_chain": self.proxy_chain, "turn": self.turn,
        }

    @classmethod
    def from_dict(cls, data):
        p = cls()
        for key, value in data.items():
            if hasattr(p, key):
                setattr(p, key, value)
        return p


# ============================================================
# PATTERN 2: Simple if/elif/else — Character creation
# ============================================================
def create_character():
    p = Player()
    slow_print("\n[SYSTEM] New user detected. Identity setup required.\n")
    p.name = input("  Enter your handle (hacker name): ").strip()

    # --- SIMPLE IF/ELSE: validate input ---
    if not p.name:
        p.name = "ghost_" + str(random.randint(100, 999))
        slow_print(f"  No name? Fine. You're now '{p.name}'.")
    elif len(p.name) > 20:
        p.name = p.name[:20]
        slow_print(f"  Too long. Truncated to '{p.name}'.")
    else:
        slow_print(f"  Welcome, {p.name}. Let's begin.")

    # --- IF/ELIF CHAIN: choose starting class ---
    slow_print("\n  Choose your path:")
    slow_print("  [1] Script Kiddie  — Easy start, low respect")
    slow_print("  [2] Grey Hat       — Balanced, versatile")
    slow_print("  [3] Cypherpunk     — Hard mode, high respect")

    choice = input("\n  > ").strip()

    if choice == "1":
        p.skill = 2
        p.reputation = -10
        p.bitcoin = 80
        slow_print("  You copied your first exploit from a forum. Everyone starts somewhere.")
    elif choice == "2":
        p.skill = 3
        p.reputation = 10
        p.bitcoin = 50
        slow_print("  You walk the line between legal and illegal. Interesting.")
    elif choice == "3":
        p.skill = 4
        p.reputation = 30
        p.bitcoin = 20
        slow_print("  Privacy is a right, not a privilege. Respect.")
    else:
        # --- DEFAULT / FALLBACK condition ---
        p.skill = 3
        p.reputation = 0
        slow_print("  Invalid choice. You're a wildcard. We'll see how this goes.")

    return p


# ============================================================
# PATTERN 3: Nested conditions — The Tool Shop
# ============================================================
def tool_shop(p):
    slow_print("\n[DARKNET MARKET] — Tools for sale\n")

    # --- NUMBERED LIST for easier input ---
    tool_names = list(TOOLS_SHOP.keys())
    for i, name in enumerate(tool_names):
        info = TOOLS_SHOP[name]
        # --- TERNARY OPERATOR: one-line condition ---
        owned = " [OWNED]" if name in p.tools else ""
        line = f"  [{i+1}] {name:<15} {info['price']} BTC | Skill {info['skill_req']}+ | {info['desc']}{owned}"
        slow_print(line, 0.01)

    slow_print(f"\n  Your BTC: {p.bitcoin} | Your Skill: {p.skill}")
    choice = input("\n  Buy # or name (or 'back'): ").strip().lower()

    if choice == "back":
        return

    # --- FUZZY MATCHING: accept number or partial name ---
    if choice.isdigit():
        idx = int(choice) - 1
        selected = tool_names[idx] if 0 <= idx < len(tool_names) else None
    else:
        # --- LIST COMPREHENSION with condition: find partial match ---
        matches = [t for t in tool_names if choice in t]
        selected = matches[0] if len(matches) == 1 else None
        if not selected and matches:
            slow_print(f"  Multiple matches: {', '.join(matches)}. Be more specific.")
            return

    # --- GUARD CLAUSE: bail if no match ---
    if selected is None:
        slow_print("  [ERROR] Item not found on darknet.")
        return

    tool = TOOLS_SHOP[selected]

    # --- NESTED CONDITIONS: multiple checks before purchase ---
    if selected in p.tools:
        # --- SPECIAL CASE: proxy chains stack ---
        if selected == "proxy_chain" and p.proxy_chain < 3:
            if p.bitcoin >= tool["price"]:
                p.bitcoin -= tool["price"]
                p.proxy_chain += 1
                slow_print(f"  Proxy layer added. Chain depth: {p.proxy_chain}/3")
            else:
                slow_print("  [ERROR] Insufficient BTC.")
        else:
            slow_print("  You already own this.")
    elif p.bitcoin < tool["price"]:
        slow_print("  [ERROR] Insufficient BTC. Go earn some.")
    elif p.skill < tool["skill_req"]:
        slow_print(f"  [ERROR] Need skill level {tool['skill_req']}. You're at {p.skill}.")
    else:
        # --- ALL CONDITIONS PASSED ---
        p.bitcoin -= tool["price"]
        p.tools.append(selected)

        if selected == "vpn":
            p.vpn_active = True
            slow_print("  VPN activated. Your IP is now hidden.")
        elif selected == "proxy_chain":
            p.proxy_chain = 1
            slow_print("  Proxy chain initiated. Layer 1/3 active.")
        else:
            slow_print(f"  '{selected}' downloaded to your arsenal.")


# ============================================================
# PATTERN 4: Complex boolean logic + mission chains — Mission system
# ============================================================
def show_missions(p):
    slow_print("\n[MISSION BOARD] — Choose your target\n")

    for i, m in enumerate(MISSIONS):
        # --- COMPOUND BOOLEAN: check multiple states at once ---
        already_done = m["id"] in p.completed and not m["repeatable"]
        has_skill = p.skill >= m["min_skill"]
        has_tool = m["requires_tool"] is None or m["requires_tool"] in p.tools
        # --- MISSION CHAIN: check if prerequisite is done ---
        unlocked = m["unlock_after"] is None or m["unlock_after"] in p.completed

        # --- CHAINED TERNARY (use sparingly — but know it exists) ---
        tag = "[DONE]" if already_done else "[LOCKED]" if not unlocked else "[LOCKED]" if not (has_skill and has_tool) else "[REPEAT]" if m["repeatable"] else "[OPEN]"

        # --- TERNARY: label repeatable missions ---
        kind = " (side job)" if m["repeatable"] else ""
        slow_print(f"  [{i+1}] {m['name']:<35} Diff: {m['difficulty']} | {tag}{kind}", 0.01)

    choice = input("\n  Select mission # (or 'back'): ").strip()

    if choice == "back":
        return

    # --- GUARD CLAUSE pattern: exit early on bad input ---
    if not choice.isdigit():
        slow_print("  [ERROR] Invalid selection.")
        return

    idx = int(choice) - 1
    if idx < 0 or idx >= len(MISSIONS):
        slow_print("  [ERROR] Mission not found.")
        return

    mission = MISSIONS[idx]
    attempt_mission(p, mission)


def attempt_mission(p, mission):
    m = mission

    # --- GUARD CLAUSES: a chain of early returns ---
    if m["id"] in p.completed and not m["repeatable"]:
        slow_print("  Already completed. Move on to bigger targets.")
        return

    if m["unlock_after"] is not None and m["unlock_after"] not in p.completed:
        slow_print(f"  [LOCKED] Complete '{m['unlock_after']}' first.")
        return

    if p.skill < m["min_skill"]:
        slow_print(f"  [DENIED] Need skill {m['min_skill']}. You have {p.skill}.")
        return

    # --- FIXED: check requires_tool properly (no None in list) ---
    if m["requires_tool"] and m["requires_tool"] not in p.tools:
        slow_print(f"  [DENIED] Requires '{m['requires_tool']}'. Buy it from the darknet.")
        return

    slow_print(f"\n  [INITIATING] {m['name']}...")
    slow_print("  Connecting", 0.05)
    for _ in range(3):
        time.sleep(0.4)
        sys.stdout.write(".")
        sys.stdout.flush()
    print()

    # --- COMPLEX BOOLEAN EXPRESSION: calculate success ---
    base_chance = 0.5
    skill_bonus = (p.skill - m["difficulty"]) * 0.1
    # --- FIXED: truthiness check before 'in' ---
    tool_bonus = 0.15 if m["requires_tool"] and m["requires_tool"] in p.tools else 0
    rep_bonus = 0.05 if p.reputation > 30 else -0.05 if p.reputation < -20 else 0

    success_chance = base_chance + skill_bonus + tool_bonus + rep_bonus
    # --- MIN/MAX as conditional clamping ---
    success_chance = max(0.1, min(0.95, success_chance))

    roll = random.random()
    success = roll < success_chance

    # --- DETECTION SYSTEM: layered condition reduction ---
    detection_risk = m["detection_risk"]

    if p.vpn_active:
        detection_risk *= 0.5
    if p.proxy_chain > 0:
        detection_risk *= (1 - p.proxy_chain * 0.2)
    # --- 'and' short-circuit: second condition only checked if first is True ---
    if detection_risk > 0.3 and "rootkit" not in p.tools:
        detection_risk += 0.1

    detected = random.random() < detection_risk

    # --- MULTI-BRANCH OUTCOME: success × detection matrix ---
    if success and not detected:
        slow_print(f"  [SUCCESS] Clean hack. +{m['reward_btc']} BTC, +{m['reward_rep']} rep")
        p.bitcoin += m["reward_btc"]
        p.reputation += m["reward_rep"]
        p.skill = min(10, p.skill + m["reward_skill"])
        if m["id"] not in p.completed:
            p.completed.append(m["id"])

    elif success and detected:
        half_btc = m["reward_btc"] // 2
        half_rep = m["reward_rep"] // 2
        slow_print(f"  [PARTIAL] Got the data but left traces. +{half_btc} BTC, -{half_rep} rep")
        p.bitcoin += half_btc
        p.reputation -= half_rep
        # --- HEAT SYSTEM: partial success still raises heat ---
        p.heat = min(100, p.heat + 15)
        if m["id"] not in p.completed:
            p.completed.append(m["id"])

    elif not success and not detected:
        slow_print("  [FAILED] Couldn't break through. But at least no one noticed.")
        p.skill = min(10, p.skill + 1)  # learn from failure

    else:  # not success and detected
        slow_print("  [BUSTED] Failed AND got caught. This is bad.")
        p.reputation -= 20
        # --- HEAT SPIKE: worst outcome = big heat increase ---
        p.heat = min(100, p.heat + 30)


# ============================================================
# PATTERN 5: match/case — Random encounter system (Python 3.10+)
# ============================================================
def random_encounter(p):
    """20% chance of a random event each turn."""
    if random.random() > 0.2:
        return

    event = random.choice(["feds", "bounty", "leak", "ally", "crash"])

    slow_print("\n  ⚡ RANDOM EVENT ⚡\n")

    # --- MATCH/CASE: structural pattern matching (Python 3.10+) ---
    match event:
        case "feds":
            slow_print("  [FBI] Agents are scanning your network!")
            # --- COMPOUND CONDITION with 'or' ---
            if p.is_protected:
                slow_print("  Your defenses held. They moved on.")
                p.heat = max(0, p.heat - 5)
            elif p.reputation > 50:
                slow_print("  An ally tipped you off in time. Close call.")
            else:
                slow_print("  They found your trail. +25 heat, -30 rep.")
                p.reputation -= 30
                p.heat = min(100, p.heat + 25)

        case "bounty":
            amount = random.randint(20, 80)
            slow_print(f"  [BOUNTY] Someone posted a {amount} BTC job on the darknet.")
            # --- SHORT CONDITIONAL BLOCK ---
            if p.skill >= 4:
                slow_print(f"  Auto-completed. +{amount} BTC")
                p.bitcoin += amount
            else:
                slow_print("  Too complex for your skill level. Passed.")

        case "leak":
            slow_print("  [DATA LEAK] A password dump just dropped.")
            # --- 'not in' condition ---
            if "keylogger" not in p.tools:
                slow_print("  You could exploit this with a keylogger...")
            else:
                p.bitcoin += 25
                p.skill = min(10, p.skill + 1)
                slow_print("  Used your keylogger to profit. +25 BTC, +1 skill.")

        case "ally":
            slow_print("  [CONTACT] A fellow hacker wants to team up.")
            # --- CONDITIONAL EXPRESSION in assignment ---
            bonus = 20 if p.reputation > 20 else 5
            p.bitcoin += bonus
            slow_print(f"  They shared +{bonus} BTC with you.")

        case "crash":
            slow_print("  [SYSTEM] Bitcoin market crashed!")
            loss = p.bitcoin // 4
            # --- WALRUS OPERATOR (:=) — assign and check in one line ---
            if (remaining := p.bitcoin - loss) > 0:
                p.bitcoin = remaining
                slow_print(f"  Lost {loss} BTC. You have {remaining} left.")
            else:
                slow_print("  You're broke. Time to hustle.")
                p.bitcoin = 0


# ============================================================
# PATTERN 6: Heat decay + multi-threshold conditions
# ============================================================
def decay_heat(p):
    """Heat decays each turn — faster if protected."""
    if p.heat <= 0:
        return

    # --- CONDITIONAL DECAY RATE ---
    if p.vpn_active and p.proxy_chain >= 2:
        decay = 8
    elif p.vpn_active:
        decay = 5
    elif p.proxy_chain > 0:
        decay = 3
    else:
        decay = 1

    p.heat = max(0, p.heat - decay)


# ============================================================
# PATTERN 7: Save/Load — File I/O with conditions
# ============================================================
def save_game(p):
    """Save player state to JSON."""
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(p.to_dict(), f, indent=2)
        slow_print("  [SAVED] Progress encrypted to disk.")
    except IOError:
        slow_print("  [ERROR] Save failed. Disk compromised?")


def load_game():
    """Load player from JSON, with validation."""
    # --- GUARD: check file exists ---
    if not os.path.exists(SAVE_FILE):
        return None

    try:
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
    except (json.JSONDecodeError, IOError):
        slow_print("  [ERROR] Save file corrupted. Starting fresh.")
        return None

    # --- VALIDATE: check required fields exist ---
    required = ["name", "skill", "bitcoin"]
    if not all(key in data for key in required):
        slow_print("  [ERROR] Save file incomplete. Starting fresh.")
        return None

    # --- RANGE CHECK: make sure values are sane ---
    if not (1 <= data.get("skill", 0) <= 10):
        slow_print("  [WARNING] Skill out of range. Clamping.")
        data["skill"] = max(1, min(10, data.get("skill", 1)))

    if data.get("bitcoin", 0) < 0:
        data["bitcoin"] = 0

    return Player.from_dict(data)


# ============================================================
# PATTERN 8: while loops with conditions — Game loop
# ============================================================
def show_status(p):
    slow_print(f"\n  ┌─── {p.name} ─── Turn {p.turn}", 0.01)
    slow_print(f"  │ Skill: {p.skill}/10  |  Rep: {p.reputation}  |  BTC: {p.bitcoin}", 0.01)

    # --- CONDITIONAL STRING BUILDING ---
    tools_str = ", ".join(p.tools) if p.tools else "none"
    slow_print(f"  │ Tools: {tools_str}", 0.01)

    # --- HEAT-BASED STATUS with thresholds ---
    heat_bar = "█" * (p.heat // 10) + "░" * (10 - p.heat // 10)
    if p.heat >= 80:
        alert = f"🔴 {p.status} [{heat_bar}] {p.heat}/100"
    elif p.heat >= 50:
        alert = f"🟠 {p.status} [{heat_bar}] {p.heat}/100"
    elif p.heat >= 20:
        alert = f"🟡 {p.status} [{heat_bar}] {p.heat}/100"
    else:
        alert = f"🟢 {p.status} [{heat_bar}] {p.heat}/100"
    slow_print(f"  │ Heat: {alert}", 0.01)

    # --- PROGRESS CHECK with 'all()' — pythonic condition ---
    story_missions = [m for m in MISSIONS if not m["repeatable"]]
    all_done = all(m["id"] in p.completed for m in story_missions)
    done_count = sum(1 for m in story_missions if m["id"] in p.completed)
    slow_print(f"  │ Story: {done_count}/{len(story_missions)}", 0.01)
    slow_print(f"  └{'─' * 30}", 0.01)

    if all_done:
        slow_print("\n  [YOU WIN] All story missions complete. You are a legend.")
        return True
    return False


def game_over_check(p):
    """Multiple losing conditions."""
    # --- HEAT THRESHOLD: arrested at max heat + bad rep ---
    if p.heat >= 100 and p.reputation < -20:
        slow_print("\n  [GAME OVER] Maximum heat. Arrested. No allies left to help.")
        return True

    # --- COMPOUND: high heat, no money, no protection ---
    if p.heat >= 80 and p.bitcoin < 10 and not p.is_protected:
        slow_print("\n  [GAME OVER] Cornered. No BTC, no protection, heat critical.")
        return True

    if p.bitcoin < 0:
        p.bitcoin = 0

    # --- GRADUATED WARNINGS based on heat level ---
    if p.heat >= 60 and not p.is_protected:
        slow_print("\n  [WARNING] Heat is high with NO protection. Buy a VPN or proxy ASAP!")
    elif p.heat >= 40:
        slow_print("\n  [NOTICE] Heat rising. Consider going underground.")

    return False


def main():
    banner()

    # --- SAVE/LOAD: condition-driven flow ---
    loaded = None
    if os.path.exists(SAVE_FILE):
        slow_print("  [SYSTEM] Save file detected.")
        choice = input("  Load saved game? (y/n): ").strip().lower()
        if choice == "y":
            loaded = load_game()
            if loaded:
                slow_print(f"  Welcome back, {loaded.name}.")

    # --- TERNARY: use loaded player or create new one ---
    p = loaded if loaded else create_character()

    # --- WHILE LOOP with condition ---
    running = True

    while running:
        p.turn += 1

        # --- HEAT DECAY each turn ---
        decay_heat(p)

        # --- CHECK WIN/LOSE each turn ---
        if show_status(p):
            break
        if game_over_check(p):
            break

        random_encounter(p)

        slow_print("\n  What do you want to do?")
        slow_print("  [1] Missions   [2] Darknet Shop   [3] Train (+1 skill, 30 BTC)")
        slow_print("  [4] Lay Low (reduce heat)   [5] Save   [6] Quit")

        action = input("\n  > ").strip()

        # --- CLASSIC MENU with if/elif ---
        if action == "1":
            show_missions(p)
        elif action == "2":
            tool_shop(p)
        elif action == "3":
            # --- COMPOUND CONDITION for action validation ---
            if p.bitcoin >= 30 and p.skill < 10:
                p.bitcoin -= 30
                p.skill += 1
                slow_print(f"  Trained hard. Skill is now {p.skill}.")
            elif p.skill >= 10:
                slow_print("  You're already at max skill. Nothing left to learn.")
            else:
                slow_print("  Not enough BTC. Need 30.")
        elif action == "4":
            # --- GRADUATED COST: higher heat = more expensive ---
            if p.heat <= 0:
                slow_print("  Your heat is already zero. No need to hide.")
            else:
                base_cost = 15
                cost = base_cost + (p.heat // 10) * 5
                cost = cost + 20 if p.reputation < 0 else cost
                if p.bitcoin >= cost:
                    reduction = min(p.heat, 30 + (10 if p.is_protected else 0))
                    p.bitcoin -= cost
                    p.heat = max(0, p.heat - reduction)
                    slow_print(f"  Went underground. -{cost} BTC, -{reduction} heat. Heat now: {p.heat}")
                else:
                    slow_print(f"  Need {cost} BTC to disappear. You have {p.bitcoin}.")
        elif action == "5":
            save_game(p)
        elif action == "6":
            save_choice = input("  Save before quitting? (y/n): ").strip().lower()
            if save_choice == "y":
                save_game(p)
            slow_print(f"\n  {p.name} logged off after {p.turn} turns.")
            slow_print("  'Stay paranoid. Stay free.'")
            running = False
        else:
            slow_print("  [ERROR] Unknown command.")

    slow_print("\n  === SESSION ENDED ===\n")

    # --- REPLAY LOOP ---
    again = input("  Play again? (y/n): ").strip().lower()
    if again == "y":
        main()


if __name__ == "__main__":
    main()
