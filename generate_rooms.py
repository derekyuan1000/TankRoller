1import json
import os

BASE = r"C:\Users\dyuan\Main\TankRoller"

def make_instance(obj_name, inst_name, xx, yy):
    return {
        "resourceType": "GMRInstance",
        "resourceVersion": "1.0",
        "name": inst_name,
        "colour": 4294967295,
        "frozen": False,
        "hasCreationCode": False,
        "ignore": False,
        "imageIndex": 0,
        "imageSpeed": 1.0,
        "inheritCode": False,
        "inheritedItemId": None,
        "inheritItemSettings": False,
        "isDnd": False,
        "objectId": {"name": obj_name, "path": f"objects/{obj_name}/{obj_name}.yy"},
        "properties": [],
        "rotation": 0.0,
        "scaleX": 1.0,
        "scaleY": 1.0,
        "x": xx,
        "y": yy
    }

def make_room(name, width, height, instances, bg_color_hex=4278190080):
    """Create a room .yy file."""
    return {
        "resourceType": "GMRoom",
        "resourceVersion": "1.0",
        "name": name,
        "creationCodeFile": "",
        "inheritCode": False,
        "inheritCreationOrder": False,
        "inheritLayers": False,
        "instanceCreationOrder": [
            {"name": inst["name"], "path": f"rooms/{name}/{name}.yy"} for inst in instances
        ],
        "isDnd": False,
        "layers": [
            {
                "resourceType": "GMRInstanceLayer",
                "resourceVersion": "1.0",
                "name": "Instances",
                "depth": 0,
                "effectEnabled": True,
                "effectType": None,
                "gridX": 32,
                "gridY": 32,
                "hierarchyFrozen": False,
                "inheritLayerDepth": False,
                "inheritLayerSettings": False,
                "inheritSubLayers": False,
                "inheritVisibility": False,
                "instances": instances,
                "layers": [],
                "properties": [],
                "userdefinedDepth": False,
                "visible": True
            },
            {
                "resourceType": "GMRBackgroundLayer",
                "resourceVersion": "1.0",
                "name": "Background",
                "animationFPS": 15.0,
                "animationSpeedType": 0,
                "colour": bg_color_hex,
                "depth": 100,
                "effectEnabled": True,
                "effectType": None,
                "gridX": 32,
                "gridY": 32,
                "hierarchyFrozen": False,
                "hspeed": 0.0,
                "htiled": False,
                "inheritLayerDepth": False,
                "inheritLayerSettings": False,
                "inheritSubLayers": False,
                "inheritVisibility": False,
                "layers": [],
                "properties": [],
                "spriteId": None,
                "stretch": False,
                "userdefinedAnimFPS": False,
                "userdefinedDepth": False,
                "visible": True,
                "vspeed": 0.0,
                "vtiled": False,
                "x": 0,
                "y": 0
            }
        ],
        "parent": {"name": "Rooms", "path": "folders/Rooms.yy"},
        "parentRoom": None,
        "physicsSettings": {
            "inheritPhysicsSettings": False,
            "PhysicsWorld": False,
            "PhysicsWorldGravityX": 0.0,
            "PhysicsWorldGravityY": 10.0,
            "PhysicsWorldPixToMetres": 0.1
        },
        "roomSettings": {
            "Height": height,
            "Width": width,
            "inheritRoomSettings": False,
            "persistent": False
        },
        "sequenceId": None,
        "views": [
            {"hborder":32,"hport":768,"hspeed":-1,"hview":768,"inherit":False,"objectId":None,"vborder":32,"visible":False,"vspeed":-1,"wport":1024,"wview":1024,"xport":0,"xview":0,"yport":0,"yview":0}
        ] + [
            {"hborder":32,"hport":768,"hspeed":-1,"hview":768,"inherit":False,"objectId":None,"vborder":32,"visible":False,"vspeed":-1,"wport":1024,"wview":1024,"xport":0,"xview":0,"yport":0,"yview":0}
            for _ in range(7)
        ],
        "viewSettings": {
            "clearDisplayBuffer": True,
            "clearViewBackground": True,
            "enableViews": False,
            "inheritViewSettings": False
        },
        "volume": 1.0
    }

# ============================
# LEVEL 1 - Tutorial arena
# 640x480, walled border, 2 enemies, straight path to goal
# ============================
inst_count = [0]
def next_inst():
    inst_count[0] += 1
    return f"inst_{inst_count[0]:04X}"

level1_instances = []

# Game controller (only in level 1, it's persistent)
level1_instances.append(make_instance("obj_game_controller", next_inst(), 0, 0))

# Player start - bottom left
level1_instances.append(make_instance("obj_player", next_inst(), 80, 400))

# Goal - top right
level1_instances.append(make_instance("obj_goal", next_inst(), 576, 64))

# Enemies
level1_instances.append(make_instance("obj_enemy", next_inst(), 320, 240))
level1_instances.append(make_instance("obj_enemy", next_inst(), 480, 160))

# Walls - border
# Top wall
for x in range(0, 640, 32):
    level1_instances.append(make_instance("obj_wall", next_inst(), x + 16, 16))
# Bottom wall
for x in range(0, 640, 32):
    level1_instances.append(make_instance("obj_wall", next_inst(), x + 16, 464))
# Left wall
for y in range(32, 448, 32):
    level1_instances.append(make_instance("obj_wall", next_inst(), 16, y + 16))
# Right wall
for y in range(32, 448, 32):
    level1_instances.append(make_instance("obj_wall", next_inst(), 624, y + 16))

# Some interior walls for cover
for y in range(160, 320, 32):
    level1_instances.append(make_instance("obj_wall", next_inst(), 208, y + 16))

for x in range(320, 480, 32):
    level1_instances.append(make_instance("obj_wall", next_inst(), x + 16, 304))

# ============================
# LEVEL 2 - Maze level with hidden exit
# ============================
level2_instances = []

# Player start - bottom left
level2_instances.append(make_instance("obj_player", next_inst(), 80, 400))

# Goal - top right area
level2_instances.append(make_instance("obj_goal", next_inst(), 576, 64))

# Hidden exit - behind a wall in the bottom right area (only visible on loop 2+)
level2_instances.append(make_instance("obj_hidden_exit", next_inst(), 560, 400))

# Enemies - 3 total
level2_instances.append(make_instance("obj_enemy", next_inst(), 200, 200))
level2_instances.append(make_instance("obj_enemy", next_inst(), 400, 300))
level2_instances.append(make_instance("obj_enemy", next_inst(), 500, 150))

# Border walls
for x in range(0, 640, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), x + 16, 16))
for x in range(0, 640, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), x + 16, 464))
for y in range(32, 448, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), 16, y + 16))
for y in range(32, 448, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), 624, y + 16))

# Maze interior walls
# Vertical wall segments
for y in range(64, 256, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), 160, y))
for y in range(192, 416, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), 304, y))
for y in range(64, 288, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), 448, y))

# Horizontal wall segments
for x in range(160, 320, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), x, 128))
for x in range(320, 448, 32):
    level2_instances.append(make_instance("obj_wall", next_inst(), x, 352))

# ============================
# LEVEL 3 - Gauntlet/arena with many enemies
# ============================
level3_instances = []

# Player start - bottom center
level3_instances.append(make_instance("obj_player", next_inst(), 320, 416))

# Goal - top center
level3_instances.append(make_instance("obj_goal", next_inst(), 320, 64))

# Enemies - 4 total
level3_instances.append(make_instance("obj_enemy", next_inst(), 160, 160))
level3_instances.append(make_instance("obj_enemy", next_inst(), 480, 160))
level3_instances.append(make_instance("obj_enemy", next_inst(), 160, 320))
level3_instances.append(make_instance("obj_enemy", next_inst(), 480, 320))

# Border walls
for x in range(0, 640, 32):
    level3_instances.append(make_instance("obj_wall", next_inst(), x + 16, 16))
for x in range(0, 640, 32):
    level3_instances.append(make_instance("obj_wall", next_inst(), x + 16, 464))
for y in range(32, 448, 32):
    level3_instances.append(make_instance("obj_wall", next_inst(), 16, y + 16))
for y in range(32, 448, 32):
    level3_instances.append(make_instance("obj_wall", next_inst(), 624, y + 16))

# Cover blocks in the center
for offset in [(-64, -64), (64, -64), (-64, 64), (64, 64)]:
    level3_instances.append(make_instance("obj_wall", next_inst(), 320 + offset[0], 240 + offset[1]))
    level3_instances.append(make_instance("obj_wall", next_inst(), 320 + offset[0], 240 + offset[1] + 32))

# ============================
# WIN ROOM
# ============================
win_instances = []
win_instances.append(make_instance("obj_game_controller", next_inst(), 0, 0))

# ============================
# Write all rooms
# ============================
rooms = {
    "rm_level1": make_room("rm_level1", 640, 480, level1_instances, 4281545523),  # dark green-ish
    "rm_level2": make_room("rm_level2", 640, 480, level2_instances, 4281216558),  # dark blue-ish
    "rm_level3": make_room("rm_level3", 640, 480, level3_instances, 4281869092),  # dark red-ish
    "rm_win": make_room("rm_win", 640, 480, win_instances, 4278190080),           # black
}

for room_name, room_data in rooms.items():
    folder = os.path.join(BASE, "rooms", room_name)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, f"{room_name}.yy"), "w") as f:
        json.dump(room_data, f, indent=2)

print("All rooms created successfully!")
print(f"Level 1: {len(level1_instances)} instances")
print(f"Level 2: {len(level2_instances)} instances")
print(f"Level 3: {len(level3_instances)} instances")
print(f"Win room: {len(win_instances)} instances")

