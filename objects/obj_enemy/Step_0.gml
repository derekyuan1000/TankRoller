/// @description Step Event

// Patrol movement
patrol_timer--;
if (patrol_timer <= 0) {
    patrol_dir = choose(0, 90, 180, 270);
    patrol_timer = 60 + irandom(90);
}

var _dx = lengthdir_x(move_spd, patrol_dir);
var _dy = lengthdir_y(move_spd, patrol_dir);

if (!place_meeting(x + _dx, y, obj_wall)) {
    x += _dx;
} else {
    patrol_dir = (patrol_dir + 180) mod 360;
}

if (!place_meeting(x, y + _dy, obj_wall)) {
    y += _dy;
} else {
    patrol_dir = (patrol_dir + 180) mod 360;
}

// Clamp to room
x = clamp(x, 16, room_width - 16);
y = clamp(y, 16, room_height - 16);

// Face toward player if visible
if (instance_exists(obj_player)) {
    var _dist = point_distance(x, y, obj_player.x, obj_player.y);
    if (_dist < 200) {
        facing = point_direction(x, y, obj_player.x, obj_player.y);
        // Snap to 4 directions
        if (facing >= 315 || facing < 45) facing = 0;
        else if (facing >= 45 && facing < 135) facing = 90;
        else if (facing >= 135 && facing < 225) facing = 180;
        else facing = 270;
    }
}

image_angle = facing;

// Shooting
shoot_timer--;
if (shoot_timer <= 0) {
    shoot_timer = 90 + irandom(60);
    if (instance_exists(obj_player)) {
        var _pdist = point_distance(x, y, obj_player.x, obj_player.y);
        if (_pdist < 250) {
            var _b = instance_create_layer(x, y, "Instances", obj_bullet_enemy);
            _b.direction = facing;
            _b.speed = 4;
            _b.image_angle = facing;
        }
    }
}

// Check collision with player bullets
if (place_meeting(x, y, obj_bullet)) {
    var _pb = instance_place(x, y, obj_bullet);
    if (_pb != noone) {
        instance_destroy(_pb);
        hp--;
        if (hp <= 0) {
            global.score += 100;
            instance_destroy();
        }
    }
}

