/// @description Step Event
life_timer--;
if (life_timer <= 0 || x < -10 || x > room_width + 10 || y < -10 || y > room_height + 10) {
    instance_destroy();
}

// Destroy on wall collision
if (place_meeting(x, y, obj_wall)) {
    instance_destroy();
}

