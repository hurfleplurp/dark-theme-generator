import math
import random
import tkinter as tk
from tkinter import ttk

# -----------------------------
# THEME DATABASE (Tagged System)
# -----------------------------

THEMES = {
    "power_structure": [
        # Lighter (1-2)
        {"text": "grassroots political movement", "tags": ["political"], "moral": 1},
        {"text": "innovative tech startup", "tags": ["corporate", "intellectual"], "moral": 1},
        {"text": "prestigious charity foundation", "tags": ["elite"], "moral": 1},
        {"text": "historic religious order", "tags": ["religious"], "moral": 1},
        {"text": "benevolent galactic federation", "tags": ["scifi", "political"], "moral": 1},
        {"text": "respected political family", "tags": ["political", "elite"], "moral": 2},
        {"text": "strict but fair academic institution", "tags": ["intellectual"], "moral": 2},
        {"text": "prominent art gallery", "tags": ["elite", "intellectual"], "moral": 2},
        {"text": "dedicated investigative journalism outlet", "tags": ["intellectual", "political"], "moral": 2},
        {"text": "respected magical academy", "tags": ["fantasy", "intellectual"], "moral": 2},
        # Mid (3)
        {"text": "billionaire philanthropic dynasty", "tags": ["elite", "corporate", "control"], "moral": 3},
        {"text": "political dynasty built on blackmail", "tags": ["political", "control", "elite"], "moral": 3},
        {"text": "secretive academic society", "tags": ["elite", "intellectual", "control"], "moral": 3},
        {"text": "powerful tech monopoly", "tags": ["corporate", "control"], "moral": 3},
        {"text": "megachurch with massive political influence", "tags": ["religious", "political", "control"], "moral": 3},
        {"text": "elite law firm that fixes high-profile scandals", "tags": ["corporate", "elite", "crime"], "moral": 3},
        {"text": "private intelligence agency", "tags": ["political", "crime", "control"], "moral": 3},
        {"text": "ruthless interstellar megacorporation", "tags": ["scifi", "corporate", "control"], "moral": 3},
        {"text": "ancient council of mages hiding dark secrets", "tags": ["fantasy", "elite", "control"], "moral": 3},
        # Dark (4)
        {"text": "underground fight syndicate", "tags": ["crime", "violence", "control"], "moral": 4},
        {"text": "inherited criminal empire", "tags": ["crime", "elite", "control"], "moral": 4},
        {"text": "religious cult with corporate backing", "tags": ["religious", "elite", "control"], "moral": 4},
        {"text": "high-finance hedge fund empire", "tags": ["corporate", "elite", "control"], "moral": 4},
        {"text": "secret society pulling global political strings", "tags": ["political", "elite", "obsession"], "moral": 4},
        {"text": "ruthless mercenary corporation", "tags": ["corporate", "violence", "crime"], "moral": 4},
        {"text": "dystopian AI surveillance state", "tags": ["scifi", "control", "political"], "moral": 4},
        {"text": "blood-magic nobility ruling through fear", "tags": ["fantasy", "elite", "crime", "violence"], "moral": 4},
        # Morally Bankrupt/Erotica (5)
        {"text": "human trafficking ring disguised as an escort service", "tags": ["crime", "erotica", "control"], "moral": 5},
        {"text": "underground pleasure cult", "tags": ["religious", "erotica", "obsession"], "moral": 5},
        {"text": "sadistic billionaires' private club", "tags": ["elite", "erotica", "violence"], "moral": 5},
        {"text": "black-market organ and gene-editing syndicate", "tags": ["crime", "intellectual", "violence"], "moral": 5},
        {"text": "exclusive society fueled by blackmail and deviance", "tags": ["elite", "erotica", "manipulation"], "moral": 5},
        {"text": "cybernetic flesh-peddling syndicate", "tags": ["scifi", "crime", "erotica"], "moral": 5},
        {"text": "eldritch cult sacrificing souls for ultimate pleasure", "tags": ["fantasy", "religious", "erotica", "violence"], "moral": 5},
    ],
    "relationship_dynamic": [
        # Lighter (1-2)
        {"text": "arranged marriage gradually blossoming into real affection", "tags": ["elite"], "moral": 1},
        {"text": "political rivals realizing they want the same things", "tags": ["political"], "moral": 1},
        {"text": "devout believers finding shared passion", "tags": ["religious"], "moral": 1},
        {"text": "colleagues turned lovers through a joint venture", "tags": ["corporate"], "moral": 1},
        {"text": "starship captain and their loyal alien liaison", "tags": ["scifi"], "moral": 1},
        {"text": "academic rivals forced to collaborate", "tags": ["intellectual"], "moral": 2},
        {"text": "overprotective bodyguard falling for their charge", "tags": ["crime", "obsession"], "moral": 2},
        {"text": "childhood friends navigating boundary-pushing new desires", "tags": ["obsession"], "moral": 2},
        {"text": "artist and their fascinated patron", "tags": ["elite", "obsession"], "moral": 2},
        {"text": "fated mates discovering their bond", "tags": ["fantasy"], "moral": 2},
        # Mid (3)
        {"text": "mutual blackmail disguised as romance", "tags": ["crime", "manipulation"], "moral": 3},
        {"text": "rival heirs forced into cohabitation", "tags": ["elite", "control"], "moral": 3},
        {"text": "arranged marriage used as strategic leverage", "tags": ["elite", "control"], "moral": 3},
        {"text": "boss and subordinate crossing professional lines", "tags": ["corporate", "control"], "moral": 3},
        {"text": "mentor and protege developing a consuming attraction", "tags": ["intellectual", "obsession"], "moral": 3},
        {"text": "faith leaders caught in a scandalous affair", "tags": ["religious", "manipulation"], "moral": 3},
        {"text": "android gaining sentience and obsession for their creator", "tags": ["scifi", "obsession"], "moral": 3},
        {"text": "rival spellcasters bound by an unbreakable soul-pact", "tags": ["fantasy", "manipulation"], "moral": 3},
        # Dark (4)
        {"text": "therapist crossing ethical boundaries with a dangerous client", "tags": ["intellectual", "manipulation"], "moral": 4},
        {"text": "obsessive surveillance turning into psychological domination", "tags": ["obsession", "control"], "moral": 4},
        {"text": "political fixer falling for their target", "tags": ["political", "manipulation"], "moral": 4},
        {"text": "bodyguard secretly engineering the threat they’re meant to prevent", "tags": ["crime", "violence", "manipulation"], "moral": 4},
        {"text": "corporate spy indebted to the CEO they were meant to destroy", "tags": ["corporate", "control"], "moral": 4},
        {"text": "cult leader and their most doubt-ridden follower", "tags": ["religious", "manipulation"], "moral": 4},
        {"text": "hacker enslaving the mind of a corporate executive via neural implant", "tags": ["scifi", "control", "manipulation"], "moral": 4},
        {"text": "demon corrupting the paladin sworn to destroy them", "tags": ["fantasy", "manipulation", "religious"], "moral": 4},
        # Morally Bankrupt/Erotica (5)
        {"text": "non-consensual conditioning turning into intense devotion", "tags": ["obsession", "control", "erotica"], "moral": 5},
        {"text": "master/pet dynamic enforced through systemic blackmail", "tags": ["control", "erotica", "manipulation"], "moral": 5},
        {"text": "captive gradually yielding to their captor's desires", "tags": ["crime", "erotica", "obsession"], "moral": 5},
        {"text": "sadistic mentor breaking their student for pleasure", "tags": ["intellectual", "erotica", "violence"], "moral": 5},
        {"text": "worshiper degrading themselves entirely for their deity-figure", "tags": ["religious", "erotica", "obsession"], "moral": 5},
        {"text": "complete surrender of autonomy in a high-stakes corporate environment", "tags": ["corporate", "erotica", "control"], "moral": 5},
        {"text": "hive-mind assimilating victims into a euphoric, ego-less collective", "tags": ["scifi", "erotica", "obsession"], "moral": 5},
        {"text": "vampiric master draining and conditioning their immortal thrall", "tags": ["fantasy", "erotica", "control"], "moral": 5},
    ],
    "moral_decay": [
        # Lighter (1-2)
        {"text": "bending rules for affection without malicious intent", "tags": ["obsession", "elite"], "moral": 1},
        {"text": "keeping secrets to protect loved ones", "tags": ["crime", "political"], "moral": 1},
        {"text": "prioritizing personal happiness over strict religious dogma", "tags": ["religious"], "moral": 1},
        {"text": "breaking prime directives for love", "tags": ["scifi"], "moral": 1},
        {"text": "ignoring minor ethical breaches for the greater good", "tags": ["political", "intellectual"], "moral": 2},
        {"text": "slowly compromising ideals for success", "tags": ["corporate"], "moral": 2},
        {"text": "using intellectual superiority to gently guide others", "tags": ["intellectual", "manipulation"], "moral": 2},
        {"text": "using forbidden magic slightly to protect the vulnerable", "tags": ["fantasy"], "moral": 2},
        # Mid (3)
        {"text": "calculated betrayal for social ascension", "tags": ["elite", "corporate"], "moral": 3},
        {"text": "engineering crisis to test loyalty", "tags": ["control", "crime"], "moral": 3},
        {"text": "trauma bonds mistaken for fate", "tags": ["obsession"], "moral": 3},
        {"text": "manipulating public opinion for personal gain", "tags": ["political", "manipulation"], "moral": 3},
        {"text": "justifying cruel intellectual experiments", "tags": ["intellectual", "control"], "moral": 3},
        {"text": "using faith as a shield for questionable actions", "tags": ["religious", "manipulation"], "moral": 3},
        {"text": "erasing someone's traumatic memories without consent for 'their own good'", "tags": ["scifi", "control"], "moral": 3},
        {"text": "sacrificing a few innocent lives to power a warding spell", "tags": ["fantasy", "manipulation"], "moral": 3},
        # Dark (4)
        {"text": "power used as emotional conditioning", "tags": ["control"], "moral": 4},
        {"text": "revenge masquerading as affection", "tags": ["crime", "manipulation"], "moral": 4},
        {"text": "weaponized religious guilt", "tags": ["religious", "control"], "moral": 4},
        {"text": "strategic humiliation as intimacy", "tags": ["control", "manipulation"], "moral": 4},
        {"text": "destroying someone's career completely to isolate them", "tags": ["corporate", "obsession"], "moral": 4},
        {"text": "political assassination of character to force dependence", "tags": ["political", "control"], "moral": 4},
        {"text": "rewriting a partner's personality code to make them 'perfect'", "tags": ["scifi", "control", "obsession"], "moral": 4},
        {"text": "using blood magic to enforce absolute loyalty", "tags": ["fantasy", "control", "violence"], "moral": 4},
        # Morally Bankrupt/Erotica (5)
        {"text": "strategic humiliation and public degradation as a form of possession", "tags": ["control", "manipulation", "erotica"], "moral": 5},
        {"text": "breaking someone's spirit to rebuild them as a devoted object", "tags": ["obsession", "control", "erotica"], "moral": 5},
        {"text": "forced dependency paired with intense physical addiction", "tags": ["erotica", "obsession", "control"], "moral": 5},
        {"text": "ritualistic sacrifice of morals for exquisite pleasure", "tags": ["religious", "erotica", "violence"], "moral": 5},
        {"text": "absolute corruption of innocence as a power play", "tags": ["crime", "erotica", "manipulation"], "moral": 5},
        {"text": "intellectual destruction leaving only primal submission", "tags": ["intellectual", "erotica", "control"], "moral": 5},
        {"text": "addicting a populace to simulated neural-pleasure to enslave them", "tags": ["scifi", "erotica", "control", "manipulation"], "moral": 5},
        {"text": "warping flesh and mind through chaotic magic to create the perfect plaything", "tags": ["fantasy", "erotica", "violence", "obsession"], "moral": 5},
    ],
    "setting_modifier": [
        # Lighter (1-2)
        {"text": "inside a prestigious but demanding university", "tags": ["intellectual"], "moral": 1},
        {"text": "in a sleek, fast-paced corporate headquarters", "tags": ["corporate"], "moral": 1},
        {"text": "within a historic, quiet monastery", "tags": ["religious"], "moral": 1},
        {"text": "in a vibrant, high-end art district", "tags": ["elite", "intellectual"], "moral": 1},
        {"text": "on a sprawling, peaceful deep-space station", "tags": ["scifi"], "moral": 1},
        {"text": "within an enchanted, glowing elven sanctuary", "tags": ["fantasy"], "moral": 1},
        {"text": "in a bustling, slightly corrupt metropolitan city", "tags": ["crime", "political"], "moral": 2},
        {"text": "at a lavish countryside estate during a gala", "tags": ["elite"], "moral": 2},
        {"text": "at a heavily guarded political summit", "tags": ["political", "control"], "moral": 2},
        # Mid (3)
        {"text": "within a glass-tower financial district", "tags": ["corporate"], "moral": 3},
        {"text": "inside an elite boarding institution", "tags": ["elite", "intellectual"], "moral": 3},
        {"text": "across private islands owned by the ultra-wealthy", "tags": ["elite"], "moral": 3},
        {"text": "in the sprawling halls of a national parliament", "tags": ["political"], "moral": 3},
        {"text": "in a heavily fortified luxury compound", "tags": ["elite", "control"], "moral": 3},
        {"text": "at a controversial megachurch campus", "tags": ["religious", "corporate"], "moral": 3},
        {"text": "in a neon-drenched cyberpunk slum", "tags": ["scifi", "crime"], "moral": 3},
        {"text": "in a city built upon the bones of a dead god", "tags": ["fantasy", "religious"], "moral": 3},
        # Dark (4)
        {"text": "in a politically unstable capital", "tags": ["political"], "moral": 4},
        {"text": "in a hyper-controlled gated community", "tags": ["elite", "control"], "moral": 4},
        {"text": "set within a decaying coastal city", "tags": ["crime"], "moral": 4},
        {"text": "inside a sterile, isolated research facility", "tags": ["intellectual", "obsession"], "moral": 4},
        {"text": "in a brutalist corporate arcology", "tags": ["corporate", "control"], "moral": 4},
        {"text": "at a secluded spiritual retreat with no way out", "tags": ["religious", "manipulation"], "moral": 4},
        {"text": "aboard a derelict, hostile generation ship", "tags": ["scifi", "violence"], "moral": 4},
        {"text": "deep within an inescapable cursed labyrinth", "tags": ["fantasy", "violence"], "moral": 4},
        # Morally Bankrupt/Erotica (5)
        {"text": "deep within an underground, lawless pleasure labyrinth", "tags": ["erotica", "crime"], "moral": 5},
        {"text": "in a secluded torture facility hidden from the world", "tags": ["violence", "erotica", "control"], "moral": 5},
        {"text": "on a private yacht used for exclusive, depraved auctions", "tags": ["elite", "erotica", "crime"], "moral": 5},
        {"text": "in a soundproofed penthouse designed for absolute subjugation", "tags": ["corporate", "erotica", "obsession"], "moral": 5},
        {"text": "within a desecrated cathedral turned hedonistic temple", "tags": ["religious", "erotica", "violence"], "moral": 5},
        {"text": "at a black-site lab focused on intense psychological conditioning", "tags": ["intellectual", "erotica", "control"], "moral": 5},
        {"text": "inside a virtual reality designed solely for endless, boundary-less torment and ecstasy", "tags": ["scifi", "erotica", "control"], "moral": 5},
        {"text": "in the Abyssal planes where pleasure and agony are indistinguishable", "tags": ["fantasy", "erotica", "violence", "obsession"], "moral": 5},
    ]
}

CATEGORY_TAGS = {
    "Completely Random": None,
    "Sci-Fi / Cyberpunk": ["scifi"],
    "High Fantasy / Magic": ["fantasy"],
    "Crime Focused": ["crime", "violence"],
    "Elite / Corporate": ["elite", "corporate"],
    "Political": ["political"],
    "Psychological Obsession": ["obsession", "manipulation", "control"],
    "Religious Power": ["religious"],
    "Intellectual / Academic": ["intellectual"],
    "Erotica / Taboo": ["erotica", "violence"]
}

MORAL_LABELS = {
    1: "Not Quite Wholesome (1)",
    2: "Grey Area (2)",
    3: "Questionable (3)",
    4: "Corrupt (4)",
    5: "Morally Bankrupt (5)"
}

# -----------------------------
# LOGIC
# -----------------------------

def filter_by_tags(options, required_tags):
    if not required_tags:
        return options
    filtered = []
    for item in options:
        if any(tag in item["tags"] for tag in required_tags):
            filtered.append(item)
    return filtered if filtered else options


def calculate_weight(item_moral, target_moral, sigma=1.0):
    # Standard normal distribution weighting centered around target_moral
    # We use exp(-0.5 * ((x - mu) / sigma)^2). With sigma=1.0, 
    # a distance of 0 -> weight=1.0, distance of 1 -> weight=0.606, distance of 2 -> weight=0.135
    # Add a small base value so nothing is absolutely impossible (0.01)
    weight = math.exp(-0.5 * ((item_moral - target_moral) / sigma) ** 2)
    return max(0.01, weight)


def select_with_weight(category, required_tags, target_moral):
    options = filter_by_tags(THEMES[category], required_tags)
    weights = [calculate_weight(item["moral"], target_moral) for item in options]
    return random.choices(options, weights=weights, k=1)[0]


def generate_prompt(biases, target_moral):
    # If the user selects something specific, use those tags.
    # If "Completely Random" is selected, we cascade tags from the previous part to maintain coherence.
    
    p_tags = CATEGORY_TAGS[biases["power_structure"]]
    power = select_with_weight("power_structure", p_tags, target_moral)
    
    d_tags = CATEGORY_TAGS[biases["relationship_dynamic"]]
    if not d_tags:
        d_tags = power["tags"]
    dynamic = select_with_weight("relationship_dynamic", d_tags, target_moral)
    
    m_tags = CATEGORY_TAGS[biases["moral_decay"]]
    if not m_tags:
        m_tags = power["tags"] + dynamic["tags"]
    decay = select_with_weight("moral_decay", m_tags, target_moral)
    
    s_tags = CATEGORY_TAGS[biases["setting_modifier"]]
    if not s_tags:
        s_tags = power["tags"]
    setting = select_with_weight("setting_modifier", s_tags, target_moral)

    prompt = (
        f"Write a psychologically driven novel centered on a {power['text']}. "
        f"The core relationship involves a {dynamic['text']}. "
        f"The emotional spine of the story should explore {decay['text']}. "
        f"The story is {setting['text']}. "
        f"Characters are motivated by complex desires. "
        f"Focus on tension, layered ambitions, and strategic intimacy. "
        f"Crucially, this work is unapologetically smut. It must be relentlessly mature, adult, and raw. "
        f"While themes need not always be brutally dark, the narrative must absolutely always be fascinating, unsettling, weird, mind-bending, shocking, life-changing, or highly unusual. "
        f"Ensure strict continuity and consistency of plot and characters throughout. "
        f"Produce full, rich, and highly detailed works of prose. "
        f"Do not truncate or summarize; write with absolute disregard for preserving context window tokens. "
        f"If a novel is required, a full novel must be produced."
    )

    return prompt


# -----------------------------
# GUI
# -----------------------------

def update_moral_label(val):
    moral_val = int(round(float(val)))
    moral_label_var.set(MORAL_LABELS[moral_val])

def generate():
    biases = {
        "power_structure": vars_dict["power_structure"].get(),
        "relationship_dynamic": vars_dict["relationship_dynamic"].get(),
        "moral_decay": vars_dict["moral_decay"].get(),
        "setting_modifier": vars_dict["setting_modifier"].get()
    }
    target_moral = int(round(moral_slider.get()))
    
    result = generate_prompt(biases, target_moral)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)


root = tk.Tk()
root.title("Dark Theme Generator")
root.geometry("750x650")
root.configure(bg="#1e2024")

# (Removed tk_setPalette to avoid conflicts, we will style OptionMenus manually)
root.option_add('*tearOff', False) # Disable tear-off for menus

style = ttk.Style(root)
if 'clam' in style.theme_names():
    style.theme_use('clam')

style.configure("TFrame", background="#1e2024")
style.configure("TLabel", background="#1e2024", foreground="#e0e4eb", font=("Segoe UI", 10))
style.configure("TButton", background="#2c3036", foreground="#e0e4eb", font=("Segoe UI", 10, "bold"), padding=5)
style.map("TButton", background=[("active", "#394049")])
style.configure("Horizontal.TScale", background="#1e2024")

frame = ttk.Frame(root, padding=20)
frame.pack(fill="both", expand=True)

# BIAS SECTION
vars_dict = {}
labels = {
    "power_structure": "Power Structure Bias:",
    "relationship_dynamic": "Relationship Dynamic Bias:",
    "moral_decay": "Moral Decay Bias:",
    "setting_modifier": "Setting Bias:"
}

for i, (key, label_text) in enumerate(labels.items()):
    ttk.Label(frame, text=label_text).grid(row=i, column=0, sticky="w", pady=8, padx=(0, 10))
    var = tk.StringVar(value="Completely Random")
    options = list(CATEGORY_TAGS.keys())
    
    # Use tk.OptionMenu instead of ttk.Combobox to ensure Windows renders dark menus
    om = tk.OptionMenu(frame, var, *options)
    om.config(
        bg="#2c3036", fg="#e0e4eb", 
        activebackground="#394049", activeforeground="#ffffff", 
        highlightthickness=0, font=("Segoe UI", 10), width=28, anchor="w",
        relief="flat"
    )
    
    # Target the inner menu popup directly
    om["menu"].config(
        bg="#2c3036", fg="#e0e4eb", 
        activebackground="#394049", activeforeground="#ffffff", 
        font=("Segoe UI", 10), relief="flat", borderwidth=1
    )
    
    om.grid(row=i, column=1, sticky="w", pady=8)
    vars_dict[key] = var

frame.columnconfigure(1, weight=1)

# MORAL ALIGNMENT SLIDER SECTION
moral_frame = ttk.Frame(frame)
moral_frame.grid(row=4, column=0, columnspan=2, pady=15, sticky="ew")
moral_frame.columnconfigure(1, weight=1)

ttk.Label(moral_frame, text="Moral Alignment:").grid(row=0, column=0, sticky="w", padx=(0, 10))

moral_slider = ttk.Scale(
    moral_frame, 
    from_=1, 
    to=5, 
    orient='horizontal', 
    command=update_moral_label
)
moral_slider.set(3) # Default to 'Questionable' (3)
moral_slider.grid(row=0, column=1, sticky="ew", padx=(0, 10))

moral_label_var = tk.StringVar(value=MORAL_LABELS[3])
moral_val_label = ttk.Label(moral_frame, textvariable=moral_label_var, font=("Segoe UI", 10, "bold"))
moral_val_label.grid(row=0, column=2, sticky="w")


button = ttk.Button(frame, text="Generate Theme Prompt", command=generate)
button.grid(row=5, column=0, columnspan=2, pady=20)

output_text = tk.Text(frame, height=10, wrap="word", bg="#15171a", fg="#e0e4eb", 
                      insertbackground="white", relief="flat", padx=15, pady=15, font=("Georgia", 11))
output_text.grid(row=6, column=0, columnspan=2, sticky="nsew")

frame.rowconfigure(6, weight=1)

root.mainloop()
