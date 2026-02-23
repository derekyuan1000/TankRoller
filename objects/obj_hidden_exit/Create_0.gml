/// @description Create Event
// Only visible/active on loop 2+
if (global.loop_count < 1) {
    visible = false;
    image_alpha = 0;
} else {
    visible = true;
    image_alpha = 0.8;
}

