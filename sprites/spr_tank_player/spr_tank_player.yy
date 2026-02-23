{
  "resourceType": "GMSprite",
  "resourceVersion": "1.0",
  "name": "spr_tank_player",
  "bbox_bottom": 31,
  "bbox_left": 0,
  "bbox_right": 31,
  "bbox_top": 0,
  "bboxMode": 0,
  "collisionKind": 1,
  "collisionTolerance": 0,
  "edgeFiltering": false,
  "frames": [
    {
      "resourceType": "GMSpriteFrame",
      "resourceVersion": "1.1",
      "name": "frame0",
      "compositeImage": {
        "resourceType": "GMSpriteImage",
        "resourceVersion": "1.0",
        "name": "frame0",
        "FrameId": {
          "name": "frame0",
          "path": "sprites/spr_tank_player/spr_tank_player.yy"
        },
        "LayerId": {
          "name": "layer0",
          "path": "sprites/spr_tank_player/spr_tank_player.yy"
        }
      },
      "images": [
        {
          "resourceType": "GMSpriteImage",
          "resourceVersion": "1.0",
          "name": "layer0",
          "FrameId": {
            "name": "frame0",
            "path": "sprites/spr_tank_player/spr_tank_player.yy"
          },
          "LayerId": {
            "name": "layer0",
            "path": "sprites/spr_tank_player/spr_tank_player.yy"
          }
        }
      ]
    }
  ],
  "gridX": 0,
  "gridY": 0,
  "height": 32,
  "HTile": false,
  "layers": [
    {
      "resourceType": "GMImageLayer",
      "resourceVersion": "1.0",
      "name": "layer0",
      "blendMode": 0,
      "displayName": "default",
      "isLocked": false,
      "opacity": 100.0,
      "visible": true
    }
  ],
  "nineSlice": null,
  "origin": 4,
  "parent": {
    "name": "Sprites",
    "path": "folders/Sprites.yy"
  },
  "preMultiplyAlpha": false,
  "sequence": {
    "resourceType": "GMSequence",
    "resourceVersion": "1.4",
    "name": "spr_tank_player",
    "autoRecord": true,
    "backdropHeight": 768,
    "backdropImageOpacity": 0.5,
    "backdropImagePath": "",
    "backdropWidth": 1366,
    "backdropXOffset": 0.0,
    "backdropYOffset": 0.0,
    "events": {
      "resourceType": "KeyframeStore<MessageEventKeyframe>",
      "resourceVersion": "1.0",
      "Keyframes": []
    },
    "eventStubScript": null,
    "eventToFunction": {},
    "length": 1.0,
    "lockOrigin": false,
    "moments": {
      "resourceType": "KeyframeStore<MomentsEventKeyframe>",
      "resourceVersion": "1.0",
      "Keyframes": []
    },
    "playback": 1,
    "playbackSpeed": 15.0,
    "playbackSpeedType": 0,
    "showBackdrop": true,
    "showBackdropImage": false,
    "timeUnits": 1,
    "tracks": [
      {
        "resourceType": "GMSpriteFramesTrack",
        "resourceVersion": "1.0",
        "name": "frames",
        "builtinName": 0,
        "events": [],
        "inheritsTrackColour": true,
        "interpolation": 1,
        "isCreationTrack": false,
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
                  "Id": {
                    "name": "frame0",
                    "path": "sprites/spr_tank_player/spr_tank_player.yy"
                  }
                }
              },
              "Disabled": false,
              "id": "keyframe0",
              "IsCreationKey": false,
              "Key": 0.0,
              "Length": 1.0,
              "Stretch": false
            }
          ]
        },
        "modifiers": [],
        "spriteId": null,
        "trackColour": 0,
        "tracks": []
      }
    ],
    "visibleRange": null,
    "volume": 1.0,
    "xorigin": 16,
    "yorigin": 16
  },
  "swatchColours": null,
  "swfPrecision": 2.525,
  "textureGroupId": {
    "name": "Default",
    "path": "texturegroups/Default"
  },
  "type": 0,
  "VTile": false,
  "width": 32
}