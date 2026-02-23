/// @description Draw Event
draw_self();

// Draw HUD
draw_set_color(c_white);
draw_set_font(-1);
draw_set_halign(fa_left);
draw_set_valign(fa_top);

// HP display
draw_text(8, 8, "HP: " + string(hp));
draw_text(8, 28, "Level: " + string(global.current_level));
draw_text(8, 48, "Loop: " + string(global.loop_count + 1));

if (global.loop_count >= 1) {
    draw_set_color(c_lime);
    draw_set_halign(fa_center);
    draw_text(room_width / 2, 8, "Something feels different...");
    draw_set_halign(fa_left);
}

draw_set_color(c_white);

