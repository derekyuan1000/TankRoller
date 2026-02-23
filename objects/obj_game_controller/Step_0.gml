/// @description Step Event

// Track current level
if (room == rm_level1) global.current_level = 1;
else if (room == rm_level2) global.current_level = 2;
else if (room == rm_level3) global.current_level = 3;

// Win screen logic
if (room == rm_win) {
    if (keyboard_check_pressed(vk_enter) || keyboard_check_pressed(vk_space)) {
        global.loop_count = 0;
        global.score = 0;
        global.current_level = 1;
        room_goto(rm_level1);
    }
}

