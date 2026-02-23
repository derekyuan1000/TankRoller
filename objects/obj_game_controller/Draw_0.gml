/// @description Draw Event

if (room == rm_win) {
    draw_set_color(c_white);
    draw_set_font(-1);
    draw_set_halign(fa_center);
    draw_set_valign(fa_middle);

    draw_text(room_width / 2, room_height / 2 - 60, "YOU BROKE THE LOOP!");
    draw_text(room_width / 2, room_height / 2 - 20, "Score: " + string(global.score));
    draw_text(room_width / 2, room_height / 2 + 20, "Loops survived: " + string(global.loop_count));

    draw_set_color(c_yellow);
    draw_text(room_width / 2, room_height / 2 + 80, "Press ENTER to play again");

    draw_set_halign(fa_left);
    draw_set_valign(fa_top);
    draw_set_color(c_white);
}

