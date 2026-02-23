/// @description Step Event

// Movement
var _mx = 0;
var _my = 0;

if (keyboard_check(vk_right) || keyboard_check(ord("D"))) { _mx = 1; facing = 0; }
if (keyboard_check(vk_left) || keyboard_check(ord("A")))  { _mx = -1; facing = 180; }
if (keyboard_check(vk_up) || keyboard_check(ord("W")))    { _my = -1; facing = 90; }
if (keyboard_check(vk_down) || keyboard_check(ord("S")))  { _my = 1; facing = 270; }

image_angle = facing;

// Move with wall collision
var _new_x = x + _mx * move_spd;
var _new_y = y + _my * move_spd;

if (!place_meeting(_new_x, y, obj_wall)) {
    x = _new_x;
}
if (!place_meeting(x, _new_y, obj_wall)) {
    y = _new_y;
}

// Clamp to room
x = clamp(x, 16, room_width - 16);
y = clamp(y, 16, room_height - 16);

// Shooting
if (shoot_cooldown > 0) shoot_cooldown--;

if (keyboard_check(vk_space) && shoot_cooldown <= 0) {
    shoot_cooldown = 15;
    var _b = instance_create_layer(x, y, "Instances", obj_bullet);
    _b.direction = facing;
    _b.speed = 6;
    _b.image_angle = facing;
}

// Invincibility timer
if (invincible > 0) {
    invincible--;
    visible = (invincible mod 4 < 2); // Flash
} else {
    visible = true;
}

// Check collision with enemy bullets
if (invincible <= 0 && place_meeting(x, y, obj_bullet_enemy)) {
    var _eb = instance_place(x, y, obj_bullet_enemy);
    if (_eb != noone) {
        instance_destroy(_eb);
        hp--;
        invincible = 60; // 1 second of invincibility
        if (hp <= 0) {
            // Respawn at start of current room
            room_restart();
        }
    }
}

// Check collision with goal
if (place_meeting(x, y, obj_goal)) {
    if (room == rm_level3) {
        global.loop_count++;
        room_goto(rm_level1);
    } else {
        room_goto_next();
    }
}

// Check collision with hidden exit (only works on loop 2+)
if (global.loop_count >= 1 && place_meeting(x, y, obj_hidden_exit)) {
    var _he = instance_place(x, y, obj_hidden_exit);
    if (_he != noone && _he.visible) {
        room_goto(rm_win);
    }
}

