"""Pixel art for Lagarto's Challenges icons.

make_all() writes <key>_icon.png for each challenge.
Patterns are text art: each character maps to a colour in PALETTE.
"""
import os

CLEAR = (0, 0, 0, 0)

PALETTE = {
    "W": (255, 255, 255, 255),
    "D": (0, 0, 0, 0)
}

PAW = ["...DD...DD...", 
       "...DD...DD...", 
       ".............", 
       ".DD.......DD.", 
       ".DD..DDD..DD.", 
       "....DDDDD....",
       "...DDDDDDD...", 
       "...DDDDDDD...",
       "....DDDDD...."]

STAG = [
    "..D..D.......D..D..",
    "..DDDD.......DDDD..",
    "...D..D.....D..D...",
    "....DDDD...DDDD....",
    ".DDD..DDDDDDD..DDD.",
    "..DDDDDDDDDDDDDDD..",
    ".....DDWDDDWDD.....",
    ".....DDDDDDDDD.....",
    "......DDDDDDD......",
    ".......DDDDD.......",
    ".......DDDDD.......",
    "........DDD........",
    ".........D........."
]


NO_TRIBE = [
        "....DDDDD....",
        "..DD.....DD..",
        ".D........DD",
        ".D.......D.D.",
        "D.......D...D",
        "D......D....D",
        "D.....D.....D",
        "D....D......D",
        "D...D.......D",
        ".D.D.......D.",
        ".DD........D.",
        "..DD.....DD..",
        "....DDDDD...."
]


TWO_BLOOD_EMBLEM = ["..D..", 
                    "..D..", 
                    ".DDD.", 
                    ".DDD.", 
                    "DDDDD", 
                    "DDDDD", 
                    "DDDDD", 
                    ".DDD."]

FISH_AND_BUBBLES = [
    "....................DD.....",
    "...................D..D....",
    "...................D..D....",
    "....................DD.....",
    "...........................",
    ".............DD........D...",
    "..............DD......D.D..",
    ".......DD....DDDDDD....D...",
    "........DD.DDDDDDDDD.......",
    "........DDDDDDDDD.DDD......",
    "........DD.DDDDDDDDD.......",
    ".......DD....DDDDDD........",
    "..............DD...........",
    ".............DD............",
    "..........................."
]

ALTAR = [
    "...............DD....",
    "..............DDDD...",
    ".............DDDDDD..",
    "...........DDDDDDD...",
    ".........DDDDDD......",
    ".......DDDDDD........",
    "....DDDDDDD..........",
    "...DDDDDD............",
    "....DDDD.............",
    ".....DD..............",
    ".....................",
    "..DDDDDDDDDDDDDDDDD..",
    "...DDDDDDDDDDDDDDD...",
    ".....DDDDDDDDDDD.....",
    "....DDDDDDDDDDDDD...."
]


STONES = [
    ".........DDDDDDD.........",
    "........DDD...DDD........",
    ".....DD.DDDD.DDDD.DD.....",
    ".....DD.DDDDDDDDD.DD.....",
    ".....DD.D.......D.DD.....",
    "..DD.DD.DD.D.D.DD.DD.DD..",
    "..DD.DD.DD.D.D.DD.DD.DD..",
    "..DD.DD.DDDD.DDDD.DD.DD..",
    "..DD.DD..DDDDDDD..DD.DD..",
    "..DD.................DD..",
    "..DD...DDDDDDDDDDD...DD..",
    "......DDD.......DDD......",
    "......DDD.......DDD......",
    "......DDD.......DDD......",
    ".......DDDDDDDDDDD.......",
    "........................."
]



MUSHROOMS = [
    "....DDDDDD............",
    "..DDD..DDDDD..........",
    ".DDDD..DDDDDD.........",
    "DDDDDDDDDD.DDD........",
    "DDD..DDDDD.DDD........",
    "DDD..DDDDDDDDD..DDD...",
    ".DDDDDDDDDDDD..DDD.D..",
    ".....DDDD.....DDDDDDD.",
    ".....DDDD.....DD.DDDD.",
    ".....DDDD.....DDDDDDD.",
    ".....DDDD.......DDD...",
    "....DDDDDD......DDD...",
    "...............DDDDD..",
    "......................"
]


CAVE_EYES = [
    "......DDDDD..DDDD........",
    "....DDD...DDDD..DDDD.....",
    "...DD..............DD....",
    "..DD....DD.DDD.DD...DD...",
    ".DD...DDDDDDDDDDDDD..DD..",
    ".D...DDDDDDDDDDDDDDD..DD.",
    "DD..DDDDDDDDDDDDDDDDD..DD",
    "DD..DDDDD.DDDDD.DDDDD..DD",
    "DD..DDDDDD.DDD.DDDDDD..DD",
    "D..DDDDDDDDDDDDDDDDDDD..D",
    "D..DDDDDDDDDDDDDDDDDDD..D",
    "D..DDDDDDDDDDDDDDDDDDD..D",
    "D.......................D",
    "DDDDDDDDDDDDDDDDDDDDDDDDD"
]


BOTTLE= [ 
         "....DDDDD....",
         "...DDDDDDD...",
         "....D...D....",
         "..DDD...DDD..",
         ".D.........D.",
         ".D..DDDDD..D.",
         ".D.DD.DDDD.D.",
         ".D.DD.DDDD.D.",
         ".D.DDDDDDD.D.",
         ".D.DDDDDDD.D.",
         ".D.DDDDDDD.D.",
         ".D.DDDDDDD.D.",
         ".D..DDDDD..D.",
         ".D.........D.",
         "..DDDDDDDDD..",
         "............."
         ]

FIRE = [
    ".......D.......",
    "...D..DD...D...",
    ".....DDDD......",
    "....DDDDDD.....",
    "...DDDDDDDD....",
    "...DDDDDDDDD...",
    "...DDDDD.DDDD..",
    "...DDDD...DDD..",
    "...DDDD.DDDDD..",
    "....DDDDDDDD...",
    ".....DDDDDD....",
    "...............",
    "..BB.......BB..", 
    "....BBBBBBB....", 
    "..BB.......BB.."
]


PELT_TRAPPER = [
    "......DDD......",
    "..DD.DDDDD.DD..",
    ".DDDDDDDDDDDDD.",
    "..DDDDDDDDDDD..",
    "...DD..D..DD...",
    "...DD.....DD...",
    "...DDD...DDD...",
    "...DDD.D.DDD...",
    "..DDDD.D.DDDD..",
    ".DDDDDDDDDDDDD.",
    "..DD.DDDDD.DD..",
    "......DDD......",
    "......DDD......",
    ".......D.......",
    "..............."
]

PELT_TRADER = [
    "......DDD......",
    "..DD.DDDDD.DD..",
    ".DDDDDDDDDDDDD.",
    "..DDDDDDDDDDD..",
    "...DDD...DDD...",
    "...DDD...DDD...",
    "...DDD...DDD...",
    "...DDD...DDD...",
    "..DDDD...DDDD..",
    ".DDDDDDDDDDDDD.",
    "..DD.DDDDD.DD..",
    "......DDD......",
    "......DDD......",
    ".......D.......",
    "..............."
]


HOURGLASS_FTK = [
    ".DDDDDDDDDDD.",
    ".DDDDDDDDDDD.",
    "..D.......D..",
    "..DD.....DD..",
    "...DD...DD...",
    "....DD.DD....",
    ".....DDD.....",
    ".....D.D.....",
    "....DD.DD....",
    "...DD...DD...",
    "..DD..D..DD..",
    "..D.DDDDD.D..",
    ".DDDDDDDDDDD.",
    ".DDDDDDDDDDD.",
    "............."
]

HOURGLASS_PHASE = [
    ".DDDDDDDDDDDDDDD.",
    "..DDDDDDDDDDDDD..",
    "...D.D.....D.D...",
    "...D.DD...DD.D...",
    "...D..DD.DD..D...",
    "...D...DDD...D...",
    "...D...D.D...D...",
    "...D..DD.DD..D...",
    "...D.DD...DD.D...",
    "...D.D..D..D.D...",
    "...D.DDDDDDD.D...",
    "..DDDDDDDDDDDDD..",
    ".DDDDDDDDDDDDDDD.",
    "................."
]


# Shown on thunderstore/icon.png.
STORE_ICONS = ["no_first_turn_kill", "insect_only", "no_campfire",
               "canine_only", "no_trade_pelts"]

CAT_FACE = [
    "...............",
    "..DD.......DD..",
    "..DDD.....DDD..",
    "..DDDDDDDDDDD..",
    "..DDDDDDDDDDD..",
    ".DDD.DDDDD.DDD.",
    "..DDDDDDDDDDD..",
    ".DDDDDD.DDDDDD.",
    "..DDDDDDDDDDD..",
    "...DDDDDDDDD...",
    ".....DDDDD.....",
    "..............."
]

SPIDER = [
    "...............",
    "...D.......D...",
    "..D.D.....D.D..",
    ".D...DDDDD...D.",
    "...DDDDDDDDD...",
    ".DD.DDDDDDD.DD.",
    "D..DDDDDDDDD..D",
    ".DD..DDDDD..DD.",
    "D...DD.D.DD...D",
    "...D..DDD..D...",
    "..D.........D..",
    "...............",
    "..............."
]

CRAB = [
    "...............",
    "..D.D.....D.D..",
    ".DDDDD...DDDDD.",
    "..DDD.D.D.DDD..",
    "...DDDDDDDDD...",
    "..DDDD.D.DDDD..",
    ".DDDDDDDDDDDDD.",
    "D.DDDDDDDDDDD.D",
    "..D..DDDDD..D..",
    ".D...........D.",
    "..............."
]

MOUSE_FACE = [
    "...............",
    ".DDDD.....DDDD.",
    "DDDDDD...DDDDDD",
    "DDDDDD...DDDDDD",
    ".DDDDDDDDDDDDD.",
    "...DDDDDDDDD...",
    "..DDD.DDD.DDD..",
    "...DDDDDDDDD...",
    ".DDDDDDDDDDDDD.",
    "....DDDDDDD....",
    "......DDD......",
    "..............."
]

GRAVESTONE = [
    ".............",
    "....DDDDD....",
    "...DDDDDDD...",
    "..DDDD.DDDD..",
    "..DDD...DDD..",
    "..DDDD.DDDD..",
    "..DDDD.DDDD..",
    "..DDDDDDDDD..",
    "..DDDDDDDDD..",
    "..DDDDDDDDD..",
    ".DDDDDDDDDDD.",
    "DDDDDDDDDDDDD",
    "............."
]

BIRD_PERCHED = [
     "...............",
    "........DDD....",
    ".......DDDDD...",
    "......DDDD.DD..",
    "......DDDDDDDD.",
    "......DDDDDD...",
    ".....DDDDDDD...",
    "....DDDD.DD....",
    "...DDDD..DD....",
    "..DDD...DD.....",
    ".DDDDDDDD......",
    "DDD...D..D.....",
    ".....DD.DD.....",
    "..............." 
]

BEETLE = [
    "................",
    ".....D.....D....",
    ".....DD...DD....",
    "......DDDDD.....",
    "..D...DDDDD...D.",
    "...DDDDD.DDDDD...",
    "....DDDD.DDDD...",
    "..DDDDDD.DDDDDD.",
    ".D..DDDD.DDDD..D",
    "....DDDD.DDDD...",
    "....DDDD.DDDD...",
    "...D.DDDDDDD.D..",
    "..D...DDDDD...D.",
    "................"
]

TURTLE = [
    ".....................",
    ".....DDDDDDDDD.......",
    "....DDDDDDDDDDD......",
    "...DDDDDDDDDDDDD.DDD.",
    "..DDDDDDDDDDDDDDDD.DD",
    "DDDDDDDDDDDDDDDDDDDDD",
    ".DDDDDDDDDDDDDDDDDD..",
    "..DDDDDDDDDDDDDDDD...",
    "....DDD.......DDD....",
    "....DDD.......DDD....",
    "....................."
]

def new_icon():
    """Empty 49x49 icon with a fully transparent background."""
    return [[CLEAR] * 49 for _ in range(49)]

def skull_base(template):
    """Creates a 49x49 challenge icon using a supplied skull silhouette."""
    img = new_icon()

    height = len(template)
    width = len(template[0])

    if width > 49 or height > 49:
        raise ValueError("Skull template exceeds the 49x49 icon canvas.")

    if any(len(row) != width for row in template):
        raise ValueError("Skull template rows must have consistent widths.")

    x0 = (49 - width) // 2
    y0 = (49 - height) // 2

    for y, row in enumerate(template):
        for x, pixel in enumerate(row):
            if pixel[3] > 0:
                img[y0 + y][x0 + x] = PALETTE["W"]

    return img




def skull_icon(template, emblem, y=10, scale=1):
    """Creates a skull icon with a centered decorative emblem on its forehead."""
    img = skull_base(template)

    width = max(len(row) for row in emblem) * scale
    x0 = (49 - width) // 2

    draw(img, emblem, x0, y, scale)

    return img

def monochrome(pattern, color="D"):
    """Converts all non-transparent pattern pixels to one color."""
    return [
        "".join(color if char != "." else "." for char in row)
        for row in pattern
    ]


def skull_event_icon(template, pattern, y=9):
    """Creates a skull icon with a monochrome event emblem."""
    img = skull_base(template)
    pattern = monochrome(pattern)

    width = max(len(row) for row in pattern)
    x0 = (49 - width) // 2

    draw(img, pattern, x0, y, 1)

    return img

def skull_two_blood_icon(template):
    """Creates a skull icon with two monochrome blood drops."""
    img = skull_base(template)

    draw(img, TWO_BLOOD_EMBLEM, 19, 10, 1)
    draw(img, TWO_BLOOD_EMBLEM, 25, 10, 1)

    return img


def draw(img, pattern, x0, y0, scale):
    """Draws a text-art pattern at (x0, y0), each char a scale x scale block."""
    for y, row in enumerate(pattern):
        for x, ch in enumerate(row):
            if ch in PALETTE:
                for dy in range(scale):
                    for dx in range(scale):
                        img[y0 + y * scale + dy][x0 + x * scale + dx] = PALETTE[ch]

def make_all(write_png, assets, positive_skull, negative_skull):
    """Writes every challenge icon and returns {snake_key: base image}."""
    icons = {}

    # Skull-based challenge icon prototypes.
    icons["canine_only"] = skull_icon(positive_skull, PAW)
    icons["aquatic_only"] = skull_icon(positive_skull, FISH_AND_BUBBLES, y=8)
    icons["feline_only"] = skull_icon(positive_skull, CAT_FACE, y=8) 
    icons["arachnid_only"] = skull_icon(positive_skull, SPIDER, y=9)
    icons["crustacean_only"] = skull_icon(positive_skull, CRAB, y=9)    
    icons["rodent_only"] = skull_icon(positive_skull, MOUSE_FACE, y=9)    
    icons["undead_only"] = skull_icon(positive_skull, GRAVESTONE, y=7)
    icons["avian_only"] = skull_icon(positive_skull, BIRD_PERCHED, y=7)    
    icons["insect_only"] = skull_icon(positive_skull, BEETLE, y=7)        
    icons["reptile_only"] = skull_icon(positive_skull, TURTLE, y=9)        
    icons["hooved_only"] = skull_icon(positive_skull, STAG, y=9)
    icons["no_tribe_only"] = skull_icon(positive_skull, NO_TRIBE, y=9)

    icons["no_bone_altar"] = skull_event_icon(positive_skull, ALTAR, y=7)
    icons["no_mysterious_stones"] = skull_event_icon(positive_skull, STONES, y=7)
    icons["no_mycologists"] = skull_event_icon(positive_skull, MUSHROOMS, y=8)
    icons["no_deck_trial"] = skull_event_icon(positive_skull, CAVE_EYES, y=7)
    icons["no_consumables"] = skull_event_icon(positive_skull, BOTTLE, y=7)
    icons["no_campfire"] = skull_event_icon(positive_skull, FIRE, y=7)
    icons["no_buy_pelts"] = skull_event_icon(positive_skull, PELT_TRAPPER, y=9)
    icons["no_trade_pelts"] = skull_event_icon(positive_skull, PELT_TRADER, y=9)

    icons["no_first_turn_kill"] = skull_event_icon(positive_skull, HOURGLASS_FTK, y=8)
    icons["no_phase_turn_kill"] = skull_event_icon(positive_skull, HOURGLASS_PHASE, y=8)
    
    icons["worthy_squirrel"] = skull_two_blood_icon(negative_skull)

    for key, img in icons.items():
        write_png(os.path.join(assets, key + "_icon.png"), img)
    return icons
