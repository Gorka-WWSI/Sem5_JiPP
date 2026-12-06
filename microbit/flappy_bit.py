def clear_buttons():
    global a_clicked, b_clicked
    a_clicked = False
    b_clicked = False

def on_button_pressed_a():
    global a_clicked
    a_clicked = True
input.on_button_pressed(Button.A, on_button_pressed_a)

def wait_for_start():
    basic.show_arrow(ArrowNames.EAST)
    clear_buttons()
    while not (a_clicked) and not (b_clicked):
        basic.pause(30)
    clear_buttons()
def send_score(player_id: str, score: number):
    global packet_id, message, expected_ack, last_received, confirmed
    packet_id = randint(1000, 9999)
    message = "S;" + ("" + str(packet_id)) + ";" + player_id + ";" + ("" + str(score))
    expected_ack = "ACK;" + ("" + str(packet_id))
    last_received = ""
    for index in range(3):
        radio.send_string(message)
        start = control.millis()
        while control.millis() - start < 400:
            if last_received == expected_ack:
                confirmed = True
                break
            basic.pause(20)
        if confirmed:
            break
    if confirmed:
        basic.show_icon(IconNames.YES)
    else:
        basic.show_icon(IconNames.NO)
    basic.pause(900)

def on_received_string(receivedString):
    global last_received
    last_received = receivedString
radio.on_received_string(on_received_string)

def on_button_pressed_b():
    global b_clicked
    b_clicked = True
input.on_button_pressed(Button.B, on_button_pressed_b)

def play_game():
    global bird_y, ticks_since_wall, wall_interval, now, last_wall_move, last_gravity, alive, a_clicked, b_clicked, score2, wall_x, wall_gap
    bird_y = 2
    ticks_since_wall = 3
    wall_interval = 520
    now = control.millis()
    last_wall_move = now
    last_gravity = now
    clear_buttons()
    alive = True
    while alive:
        now = control.millis()
        gravity_interval = Math.round(wall_interval * 0.72)
        # 1. Podbicie ptaka przyciskiem A lub B
        if a_clicked or b_clicked:
            a_clicked = False
            b_clicked = False
            if bird_y > 0:
                bird_y += 0 - 1
            last_gravity = now
        # 2. Grawitacja
        if now - last_gravity >= gravity_interval:
            if bird_y < 4:
                bird_y += 1
            last_gravity = now
        # 3. Ruch ścian i naliczanie punktów
        if now - last_wall_move >= wall_interval:
            last_wall_move = now
            score2 += 1
            new_x = []
            new_gap = []
            i = 0
            while i < len(wall_x):
                wx = wall_x[i] - 1
                wg = wall_gap[i]
                if wx == BIRD_X - 1:
                    score2 += 10
                if wx >= 0:
                    new_x.append(wx)
                    new_gap.append(wg)
                i += 1
            wall_x = new_x
            wall_gap = new_gap
            ticks_since_wall += 1
            if ticks_since_wall >= 3:
                wall_x.append(4)
                wall_gap.append(randint(0, 3))
                ticks_since_wall = 0
            wall_interval = 520 - score2 * 2
            if wall_interval < 240:
                wall_interval = 240
        # 4. Kolizja ze ścianą
        i = 0
        while i < len(wall_x):
            if wall_x[i] == BIRD_X:
                if bird_y != wall_gap[i] and bird_y != wall_gap[i] + 1:
                    alive = False
                    break
            i += 1
        # 5. Rysowanie na matrycy 5x5 (w MakeCode jasność to 0-255)
        basic.clear_screen()
        i = 0
        while i < len(wall_x):
            wx = wall_x[i]
            wg = wall_gap[i]
            for y in range(5):
                if y != wg and y != wg + 1:
                    led.plot_brightness(wx, y, 70)
            i += 1
        led.plot_brightness(BIRD_X, bird_y, 255)
        basic.pause(25)
    basic.show_icon(IconNames.SAD)
    basic.pause(700)
    basic.show_string("PKT:" + ("" + str(score2)), 80)
    return score2
def pick_player_id():
    global a_clicked, b_clicked, player_id2
    basic.show_string("ID?", 70)
    clear_buttons()
    for index2 in range(3):
        idx = 0
        basic.show_string(ALPHABET[idx], 50)
        while True:
            if a_clicked:
                a_clicked = False
                idx = (idx + 1) % len(ALPHABET)
                basic.show_string(ALPHABET[idx], 50)
            if b_clicked:
                b_clicked = False
                player_id2 = "" + player_id2 + ALPHABET[idx]
                basic.show_icon(IconNames.SMALL_DIAMOND)
                basic.pause(200)
                break
            basic.pause(25)
    basic.show_string(player_id2, 75)
    return player_id2
pid = ""
final_score = 0
wall_gap: List[number] = []
wall_x: List[number] = []
alive = False
last_gravity = 0
last_wall_move = 0
now = 0
wall_interval = 0
ticks_since_wall = 0
bird_y = 0
confirmed = False
last_received = ""
expected_ack = ""
message = ""
packet_id = 0
b_clicked = False
a_clicked = False
ALPHABET = ""
BIRD_X = 0
player_id2 = ""
score2 = 0
RADIO_GROUP = 42
BIRD_X = 1
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
radio.set_group(RADIO_GROUP)
radio.set_transmit_power(7)

def on_forever():
    global final_score, pid
    wait_for_start()
    final_score = play_game()
    pid = pick_player_id()
    send_score(pid, final_score)
basic.forever(on_forever)
