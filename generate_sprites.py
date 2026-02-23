import struct
import zlib
import os
import json

BASE = r"C:\Users\dyuan\Main\TankRoller"

def create_png(width, height, pixel_data):
    """Create a minimal PNG from RGBA pixel data (list of (r,g,b,a) tuples, row-major)."""
    def chunk(chunk_type, data):
        c = chunk_type + data
        crc = struct.pack('>I', zlib.crc32(c) & 0xffffffff)
        return struct.pack('>I', len(data)) + c + crc

    header = b'\x89PNG\r\n\x1a\n'
    ihdr = chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0))

    raw = b''
    for y in range(height):
        raw += b'\x00'  # filter none
        for x in range(width):
            idx = y * width + x
            r, g, b, a = pixel_data[idx]
            raw += struct.pack('BBBB', r, g, b, a)

    idat = chunk(b'IDAT', zlib.compress(raw))
    iend = chunk(b'IEND', b'')
    return header + ihdr + idat + iend

def make_solid_sprite(width, height, color):
    """Make a solid color sprite."""
    return [(color[0], color[1], color[2], color[3])] * (width * height)

def make_tank_sprite(width, height, body_color, barrel_color):
    """Make a simple top-down tank sprite (facing up)."""
    pixels = [(0, 0, 0, 0)] * (width * height)
    # Body (center rectangle)
    for y in range(8, 28):
        for x in range(6, 26):
            pixels[y * width + x] = body_color
    # Treads (left and right)
    for y in range(6, 30):
        for x in range(3, 7):
            pixels[y * width + x] = (60, 60, 60, 255)
        for x in range(25, 29):
            pixels[y * width + x] = (60, 60, 60, 255)
    # Barrel (top center)
    for y in range(0, 14):
        for x in range(14, 18):
            pixels[y * width + x] = barrel_color
    # Turret circle
    for y in range(12, 22):
        for x in range(10, 22):
            dx = x - 16
            dy = y - 17
            if dx*dx + dy*dy <= 25:
                pixels[y * width + x] = (
                    min(255, body_color[0] + 30),
                    min(255, body_color[1] + 30),
                    min(255, body_color[2] + 30),
                    255
                )
    return pixels

def make_bullet_sprite(width, height, color):
    """Make a small bullet sprite."""
    pixels = [(0, 0, 0, 0)] * (width * height)
    cx, cy = width // 2, height // 2
    for y in range(height):
        for x in range(width):
            dx = x - cx
            dy = y - cy
            if dx*dx + dy*dy <= (width//2 - 1)**2:
                pixels[y * width + x] = color
    return pixels

def make_wall_sprite(width, height):
    """Make a brick wall sprite."""
    pixels = [(0, 0, 0, 0)] * (width * height)
    for y in range(height):
        for x in range(width):
            # Brick pattern
            if y % 8 == 0 or x % 16 == 0:
                pixels[y * width + x] = (100, 80, 60, 255)
            else:
                pixels[y * width + x] = (160, 130, 100, 255)
    # Border
    for y in range(height):
        pixels[y * width + 0] = (80, 60, 40, 255)
        pixels[y * width + width-1] = (80, 60, 40, 255)
    for x in range(width):
        pixels[0 * width + x] = (80, 60, 40, 255)
        pixels[(height-1) * width + x] = (80, 60, 40, 255)
    return pixels

def make_goal_sprite(width, height):
    """Make a portal/goal sprite (blue swirl)."""
    pixels = [(0, 0, 0, 0)] * (width * height)
    cx, cy = width // 2, height // 2
    for y in range(height):
        for x in range(width):
            dx = x - cx
            dy = y - cy
            dist = (dx*dx + dy*dy) ** 0.5
            if dist <= 14:
                intensity = int(150 + 105 * (1 - dist/14))
                pixels[y * width + x] = (50, 50, min(255, intensity + 50), 255)
    return pixels

def make_hidden_exit_sprite(width, height):
    """Make a green glowing portal sprite."""
    pixels = [(0, 0, 0, 0)] * (width * height)
    cx, cy = width // 2, height // 2
    for y in range(height):
        for x in range(width):
            dx = x - cx
            dy = y - cy
            dist = (dx*dx + dy*dy) ** 0.5
            if dist <= 14:
                intensity = int(150 + 105 * (1 - dist/14))
                pixels[y * width + x] = (50, min(255, intensity + 50), 50, 200)
    return pixels

def make_sprite_yy(name, w, h, origin_x, origin_y):
    return {
        "resourceType": "GMSprite",
        "resourceVersion": "1.0",
        "name": name,
        "bbox_bottom": h - 1,
        "bbox_left": 0,
        "bbox_right": w - 1,
        "bbox_top": 0,
        "bboxMode": 0,
        "collisionKind": 1,
        "collisionTolerance": 0,
        "edgeFiltering": False,
        "frames": [
            {
                "resourceType": "GMSpriteFrame",
                "resourceVersion": "1.1",
                "name": "frame0",
                "compositeImage": {
                    "resourceType": "GMSpriteImage",
                    "resourceVersion": "1.0",
                    "name": "frame0",
                    "FrameId": {"name": "frame0", "path": f"sprites/{name}/{name}.yy"},
                    "LayerId": {"name": "layer0", "path": f"sprites/{name}/{name}.yy"}
                },
                "images": [
                    {
                        "resourceType": "GMSpriteImage",
                        "resourceVersion": "1.0",
                        "name": "layer0",
                        "FrameId": {"name": "frame0", "path": f"sprites/{name}/{name}.yy"},
                        "LayerId": {"name": "layer0", "path": f"sprites/{name}/{name}.yy"}
                    }
                ]
            }
        ],
        "gridX": 0,
        "gridY": 0,
        "height": h,
        "HTile": False,
        "layers": [
            {"resourceType": "GMImageLayer", "resourceVersion": "1.0", "name": "layer0",
             "blendMode": 0, "displayName": "default", "isLocked": False, "opacity": 100.0, "visible": True}
        ],
        "nineSlice": None,
        "origin": 4,
        "parent": {"name": "Sprites", "path": "folders/Sprites.yy"},
        "preMultiplyAlpha": False,
        "sequence": {
            "resourceType": "GMSequence",
            "resourceVersion": "1.4",
            "name": name,
            "autoRecord": True,
            "backdropHeight": 768,
            "backdropImageOpacity": 0.5,
            "backdropImagePath": "",
            "backdropWidth": 1366,
            "backdropXOffset": 0.0,
            "backdropYOffset": 0.0,
            "events": {"resourceType": "KeyframeStore<MessageEventKeyframe>", "resourceVersion": "1.0", "Keyframes": []},
            "eventStubScript": None,
            "eventToFunction": {},
            "length": 1.0,
            "lockOrigin": False,
            "moments": {"resourceType": "KeyframeStore<MomentsEventKeyframe>", "resourceVersion": "1.0", "Keyframes": []},
            "playback": 1,
            "playbackSpeed": 15.0,
            "playbackSpeedType": 0,
            "showBackdrop": True,
            "showBackdropImage": False,
            "timeUnits": 1,
            "tracks": [
                {
                    "resourceType": "GMSpriteFramesTrack",
                    "resourceVersion": "1.0",
                    "name": "frames",
                    "builtinName": 0,
                    "events": [],
                    "inheritsTrackColour": True,
                    "interpolation": 1,
                    "isCreationTrack": False,
                    "keyframes": {
                        "resourceType": "KeyframeStore<SpriteFrameKeyframe>",
                        "resourceVersion": "1.0",
                        "Keyframes": [
                            {
                                "resourceType": "Keyframe<SpriteFrameKeyframe>",
                                "resourceVersion": "1.0",
                                "Channels": {
                                    "0": {
                                        "resourceType": "SpriteFrameKeyframe",
                                        "resourceVersion": "1.0",
                                        "Id": {"name": "frame0", "path": f"sprites/{name}/{name}.yy"}
                                    }
                                },
                                "Disabled": False,
                                "id": "keyframe0",
                                "IsCreationKey": False,
                                "Key": 0.0,
                                "Length": 1.0,
                                "Stretch": False
                            }
                        ]
                    },
                    "modifiers": [],
                    "spriteId": None,
                    "trackColour": 0,
                    "tracks": []
                }
            ],
            "visibleRange": None,
            "volume": 1.0,
            "xorigin": origin_x,
            "yorigin": origin_y
        },
        "swatchColours": None,
        "swfPrecision": 2.525,
        "textureGroupId": {"name": "Default", "path": "texturegroups/Default"},
        "type": 0,
        "VTile": False,
        "width": w
    }

# Define all sprites
sprites = {
    "spr_tank_player": {
        "w": 32, "h": 32,
        "pixels": make_tank_sprite(32, 32, (50, 150, 50, 255), (80, 80, 80, 255))
    },
    "spr_tank_enemy": {
        "w": 32, "h": 32,
        "pixels": make_tank_sprite(32, 32, (180, 50, 50, 255), (80, 80, 80, 255))
    },
    "spr_bullet": {
        "w": 8, "h": 8,
        "pixels": make_bullet_sprite(8, 8, (255, 255, 50, 255))
    },
    "spr_wall": {
        "w": 32, "h": 32,
        "pixels": make_wall_sprite(32, 32)
    },
    "spr_goal": {
        "w": 32, "h": 32,
        "pixels": make_goal_sprite(32, 32)
    },
    "spr_hidden_exit": {
        "w": 32, "h": 32,
        "pixels": make_hidden_exit_sprite(32, 32)
    },
}

for name, data in sprites.items():
    folder = os.path.join(BASE, "sprites", name)
    os.makedirs(folder, exist_ok=True)

    # Write .yy
    yy = make_sprite_yy(name, data["w"], data["h"], data["w"]//2, data["h"]//2)
    with open(os.path.join(folder, f"{name}.yy"), "w") as f:
        json.dump(yy, f, indent=2)

    # Write composite image
    layers_folder = os.path.join(folder, "layers", "frame0")
    os.makedirs(layers_folder, exist_ok=True)

    png_data = create_png(data["w"], data["h"], data["pixels"])

    # Write the composite image (frame0.png in sprite root)
    with open(os.path.join(folder, "frame0.png"), "wb") as f:
        f.write(png_data)

    # Write the layer image
    with open(os.path.join(layers_folder, "layer0.png"), "wb") as f:
        f.write(png_data)

print("All sprites created successfully!")

