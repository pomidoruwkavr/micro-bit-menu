tryb = "MENU"
pozycja_menu = 0
LICZBA_OPCJI = 8

emotka_idx = 0
LICZBA_EMOTEK = 8

liczba_idx = 0
LICZBA_CYFR = 6

pet_glod = 80
pet_energia = 80
pet_tick = 0
pet_spi = False

motion_baza = 1024
motion_prog = 240
motion_alarm = False
motion_aktywny = True

waz = [[2, 2], [2, 3]]
kierunek = 0
jedzenie = [2, 2]
punkty = 0

choinka_krok = 0
ksztalt_idx = 0
LICZBA_KSZTALTOW = 8

def kalibruj_ruch():
    global motion_baza, motion_alarm
    motion_alarm = False
    suma = 0
    for _ in range(8):
        suma += input.acceleration(Dimension.STRENGTH)
        basic.pause(30)
    motion_baza = suma / 8

def rysuj_peta():
    basic.clear_screen()
    if pet_spi:
        basic.show_leds("""
            . . . . .
            # # . # #
            . . . . .
            . . # . .
            . . . . .
            """)
        return
    if pet_glod <= 25 or pet_energia <= 25:
        basic.show_icon(IconNames.SAD)
    elif pet_glod >= 65 and pet_energia >= 65:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_leds("""
            . # . # .
            . . . . .
            . . . . .
            . # # # .
            . . . . .
            """)

def rysuj_liczbe():
    basic.clear_screen()
    basic.show_number(liczba_idx + 1)

def rysuj_emotke():
    basic.clear_screen()
    if emotka_idx == 0:
        basic.show_icon(IconNames.SKULL)
    elif emotka_idx == 1:
        basic.show_icon(IconNames.SAD)
    elif emotka_idx == 2:
        basic.show_icon(IconNames.HAPPY)
    elif emotka_idx == 3:
        basic.show_string("$")
    elif emotka_idx == 4:
        basic.show_string("E")
    elif emotka_idx == 5:
        basic.show_leds("""
            . # . # .
            . . . . .
            . . # . .
            . . . . .
            . . . . .
            """)
    elif emotka_idx == 6:
        basic.show_leds("""
            . # . # .
            . . . . .
            . # # . .
            . . # # .
            . . . . .
            """)
    else:
        basic.show_leds("""
            . # . # .
            . . . . .
            . # # # .
            . . . # .
            . . . # .
            """)

def rysuj_choinke(krok):
    basic.clear_screen()
    led.plot_brightness(2, 0, 255 if krok % 2 == 0 else 120)
    led.plot_brightness(1, 1, 180)
    led.plot_brightness(2, 1, 220)
    led.plot_brightness(3, 1, 180)
    led.plot_brightness(0, 2, 150)
    led.plot_brightness(1, 2, 230 if krok % 2 == 0 else 140)
    led.plot_brightness(2, 2, 220)
    led.plot_brightness(3, 2, 140 if krok % 2 == 0 else 230)
    led.plot_brightness(4, 2, 150)
    led.plot_brightness(1, 3, 220)
    led.plot_brightness(2, 3, 220)
    led.plot_brightness(3, 3, 220)
    led.plot_brightness(2, 4, 180)

def rysuj_ksztalt(idx, krok):
    basic.clear_screen()
    if idx == 0:
        rysuj_choinke(krok)
    elif idx == 1:
        basic.show_leds("""
            . # # # .
            # . . . #
            # . . . #
            # . . . #
            . # # # .
            """)
    elif idx == 2:
        basic.show_leds("""
            # # # # #
            # . . . #
            # . . . #
            # . . . #
            # # # # #
            """)
    elif idx == 3:
        basic.show_leds("""
            . . # . .
            . # . # .
            . # . # .
            # . . . #
            # # # # #
            """)
    elif idx == 4:
        basic.show_leds("""
            . . . . .
            . # # # .
            # . . . #
            # # # # #
            . . . . .
            """)
    elif idx == 5:
        basic.show_leds("""
            . . # . .
            . # . # .
            # . . . #
            . # . # .
            . . # . .
            """)
    elif idx == 6:
        basic.show_leds("""
            # . . . #
            . # . # .
            . . # . .
            . # . # .
            # . . . #
            """)
    else:
        basic.show_leds("""
            . . # . .
            . # # # .
            # . # . #
            . . # . .
            . . # . .
            """)

def rysuj_menu():
    basic.clear_screen()
    if pozycja_menu == 0:
        basic.show_leds("""
            . . # # .
            . . # . #
            . . # . .
            . # # . .
            . # # . .
            """)
    elif pozycja_menu == 1:
        basic.show_leds("""
            . . # # .
            . # . # .
            . . # # .
            . # . # .
            . . # # .
            """)
    elif pozycja_menu == 2:
        basic.show_leds("""
            . . . . .
            . # # # .
            . . . . #
            . # # # .
            # . . . .
            """)
    elif pozycja_menu == 3:
        basic.show_icon(IconNames.HEART)
    elif pozycja_menu == 4:
        basic.show_icon(IconNames.HAPPY)
    elif pozycja_menu == 5:
        rysuj_ksztalt(ksztalt_idx, 0)
    elif pozycja_menu == 6:
        basic.show_icon(IconNames.DIAMOND)
    else:
        basic.show_leds("""
            . . . . #
            . . . # #
            . . # # #
            . # # # #
            # # # # #
            """)

def losuj_jedzenie():
    global jedzenie
    while True:
        x = randint(0, 4)
        y = randint(0, 4)
        zajete = False
        for segment in waz:
            if segment[0] == x and segment[1] == y:
                zajete = True
                break
        if not zajete:
            jedzenie = [x, y]
            break

def rysuj_snake():
    basic.clear_screen()
    for segment in waz:
        led.plot(segment[0], segment[1])
    led.plot_brightness(jedzenie[0], jedzenie[1], 100)

def start_snake():
    global tryb, waz, kierunek, punkty
    tryb = "SNAKE"
    waz = [[2, 2], [2, 3]]
    kierunek = 0
    punkty = 0
    losuj_jedzenie()
    music.play(music.tone_playable(659, music.beat(BeatFraction.SIXTEENTH)),
        music.PlaybackMode.IN_BACKGROUND)

def start_pet():
    global tryb, pet_spi
    tryb = "PET"
    pet_spi = False
    rysuj_peta()
    music.play(music.tone_playable(587, music.beat(BeatFraction.SIXTEENTH)),
        music.PlaybackMode.IN_BACKGROUND)

def start_motion():
    global tryb, motion_aktywny, motion_alarm
    tryb = "MOTION"
    motion_aktywny = True
    motion_alarm = False
    music.set_volume(255)
    basic.show_icon(IconNames.TARGET)
    kalibruj_ruch()
    basic.show_leds("""
        . . # . .
        . . # . .
        . . # . .
        . . . . .
        . . # . .
        """)

def wejdz_w_opcje():
    global tryb, emotka_idx, choinka_krok, ksztalt_idx, liczba_idx
    if pozycja_menu == 0:
        tryb = "SPEAKER"
        music.play(music.tone_playable(523, music.beat(BeatFraction.EIGHTH)),
            music.PlaybackMode.UNTIL_DONE)
    elif pozycja_menu == 1:
        tryb = "BT"
        music.play(music.tone_playable(784, music.beat(BeatFraction.EIGHTH)),
            music.PlaybackMode.IN_BACKGROUND)
    elif pozycja_menu == 2:
        start_snake()
    elif pozycja_menu == 3:
        start_pet()
    elif pozycja_menu == 4:
        tryb = "EMOTES"
        emotka_idx = 0
        rysuj_emotke()
    elif pozycja_menu == 5:
        tryb = "TREE"
        choinka_krok = 0
        ksztalt_idx = 0
        rysuj_ksztalt(ksztalt_idx, choinka_krok)
        music.play(music.tone_playable(659, music.beat(BeatFraction.EIGHTH)),
            music.PlaybackMode.IN_BACKGROUND)
    elif pozycja_menu == 6:
        tryb = "NUMBERS"
        liczba_idx = 0
        rysuj_liczbe()
    else:
        start_motion()

def on_button_pressed_ab():
    global pet_spi, pet_energia, motion_aktywny, motion_alarm
    if tryb == "MENU":
        wejdz_w_opcje()
    elif tryb == "SNAKE":
        start_snake()
    elif tryb == "TREE" or tryb == "NUMBERS":
        music.play(music.tone_playable(784, music.beat(BeatFraction.EIGHTH)),
            music.PlaybackMode.IN_BACKGROUND)
    elif tryb == "PET":
        pet_spi = not pet_spi
        if pet_spi:
            pet_energia = min(100, pet_energia + 20)
            music.play(music.tone_playable(392, music.beat(BeatFraction.EIGHTH)),
                music.PlaybackMode.IN_BACKGROUND)
        else:
            music.play(music.tone_playable(587, music.beat(BeatFraction.EIGHTH)),
                music.PlaybackMode.IN_BACKGROUND)
        rysuj_peta()
    elif tryb == "MOTION":
        music.stop_all_sounds()
        motion_alarm = False
        motion_aktywny = not motion_aktywny
        if motion_aktywny:
            basic.show_icon(IconNames.TARGET)
            kalibruj_ruch()
            basic.show_leds("""
                . . # . .
                . . # . .
                . . # . .
                . . . . .
                . . # . .
                """)
        else:
            basic.show_icon(IconNames.NO)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_a():
    global pozycja_menu, kierunek, emotka_idx, ksztalt_idx, liczba_idx, pet_glod, pet_energia, pet_spi, motion_prog
    basic.pause(50)
    if input.button_is_pressed(Button.B):
        return
    if tryb == "MENU":
        pozycja_menu = (pozycja_menu - 1 + LICZBA_OPCJI) % LICZBA_OPCJI
        rysuj_menu()
    elif tryb == "SNAKE":
        kierunek = (kierunek + 3) % 4
    elif tryb == "EMOTES":
        emotka_idx = (emotka_idx - 1 + LICZBA_EMOTEK) % LICZBA_EMOTEK
        rysuj_emotke()
    elif tryb == "TREE":
        ksztalt_idx = (ksztalt_idx - 1 + LICZBA_KSZTALTOW) % LICZBA_KSZTALTOW
        rysuj_ksztalt(ksztalt_idx, choinka_krok)
    elif tryb == "NUMBERS":
        liczba_idx = (liczba_idx - 1 + LICZBA_CYFR) % LICZBA_CYFR
        rysuj_liczbe()
    elif tryb == "PET":
        pet_spi = False
        pet_glod = min(100, pet_glod + 25)
        pet_energia = min(100, pet_energia + 5)
        music.play(music.tone_playable(659, music.beat(BeatFraction.SIXTEENTH)),
            music.PlaybackMode.IN_BACKGROUND)
        basic.show_icon(IconNames.HEART)
        basic.pause(250)
        rysuj_peta()
    elif tryb == "MOTION":
        motion_prog = max(100, motion_prog - 40)
        basic.show_number(motion_prog // 40)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global pozycja_menu, kierunek, emotka_idx, ksztalt_idx, liczba_idx, pet_energia, pet_glod, pet_spi, motion_prog
    basic.pause(50)
    if input.button_is_pressed(Button.A):
        return
    if tryb == "MENU":
        pozycja_menu = (pozycja_menu + 1) % LICZBA_OPCJI
        rysuj_menu()
    elif tryb == "SNAKE":
        kierunek = (kierunek + 1) % 4
    elif tryb == "EMOTES":
        emotka_idx = (emotka_idx + 1) % LICZBA_EMOTEK
        rysuj_emotke()
    elif tryb == "TREE":
        ksztalt_idx = (ksztalt_idx + 1) % LICZBA_KSZTALTOW
        rysuj_ksztalt(ksztalt_idx, choinka_krok)
    elif tryb == "NUMBERS":
        liczba_idx = (liczba_idx + 1) % LICZBA_CYFR
        rysuj_liczbe()
    elif tryb == "PET":
        pet_spi = False
        pet_energia = max(0, pet_energia - 15)
        pet_glod = max(0, pet_glod - 10)
        music.play(music.tone_playable(880, music.beat(BeatFraction.SIXTEENTH)),
            music.PlaybackMode.IN_BACKGROUND)
        basic.show_icon(IconNames.SURPRISED)
        basic.pause(250)
        rysuj_peta()
    elif tryb == "MOTION":
        motion_prog = min(600, motion_prog + 40)
        basic.show_number(motion_prog // 40)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_logo_pressed():
    global tryb, motion_alarm
    music.stop_all_sounds()
    motion_alarm = False
    tryb = "MENU"
    music.play(music.tone_playable(523, music.beat(BeatFraction.SIXTEENTH)),
        music.PlaybackMode.IN_BACKGROUND)
    rysuj_menu()
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_gesture_shake():
    global motion_alarm
    if tryb == "SNAKE":
        return
    if tryb == "MOTION" and motion_aktywny:
        motion_alarm = True
        return
    for _ in range(3):
        basic.show_leds("""
            . # . # .
            . # . # .
            . . . . .
            . # # # .
            . # # # .
            """)
        basic.pause(180)
        basic.show_leds("""
            . # . # .
            . # . # .
            . . . . .
            # # # # #
            . . . . .
            """)
        basic.pause(180)
    if tryb == "MENU":
        rysuj_menu()
    elif tryb == "EMOTES":
        rysuj_emotke()
    elif tryb == "TREE":
        rysuj_ksztalt(ksztalt_idx, choinka_krok)
    elif tryb == "NUMBERS":
        rysuj_liczbe()
    elif tryb == "PET":
        rysuj_peta()
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_forever():
    global tryb, waz, punkty, choinka_krok, pet_glod, pet_energia, pet_tick, motion_alarm

    pet_tick += 1
    if pet_tick % 35 == 0:
        if pet_spi:
            pet_energia = min(100, pet_energia + 8)
            pet_glod = max(0, pet_glod - 3)
        else:
            pet_glod = max(0, pet_glod - 5)
            pet_energia = max(0, pet_energia - 4)

    if tryb == "MENU" or tryb == "EMOTES" or tryb == "NUMBERS":
        basic.pause(150)
        return

    if tryb == "MOTION":
        if not motion_aktywny:
            basic.pause(150)
            return
        sila = input.acceleration(Dimension.STRENGTH)
        if abs(sila - motion_baza) > motion_prog:
            motion_alarm = True
        if motion_alarm:
            music.set_volume(255)
            basic.show_leds("""
                # # # # #
                # # # # #
                # # # # #
                # # # # #
                # # # # #
                """)
            music.play(music.tone_playable(2637, 140), music.PlaybackMode.UNTIL_DONE)
            basic.clear_screen()
            music.play(music.tone_playable(1975, 140), music.PlaybackMode.UNTIL_DONE)
        else:
            basic.pause(70)
        return

    if tryb == "PET":
        rysuj_peta()
        basic.pause(450)
        return

    if tryb == "TREE":
        choinka_krok = (choinka_krok + 1) % 2
        if ksztalt_idx == 0:
            rysuj_choinke(choinka_krok)
        basic.pause(450)
        return

    if tryb == "SPEAKER":
        poziom = input.sound_level()
        led.plot_bar_graph(poziom, 255)
        if poziom > 110:
            music.play(music.tone_playable(poziom * 3 + 220, 60),
                music.PlaybackMode.IN_BACKGROUND)
        basic.pause(90)
        return

    if tryb == "BT":
        led.toggle(4, 0)
        basic.pause(350)
        return

    if tryb == "SNAKE":
        glowa = waz[0]
        nx = glowa[0]
        ny = glowa[1]

        if kierunek == 0:
            ny -= 1
        elif kierunek == 1:
            nx += 1
        elif kierunek == 2:
            ny += 1
        elif kierunek == 3:
            nx -= 1

        if nx < 0 or nx > 4 or ny < 0 or ny > 4:
            tryb = "MENU"
            music.play(music.tone_playable(220, music.beat(BeatFraction.QUARTER)),
                music.PlaybackMode.IN_BACKGROUND)
            basic.show_icon(IconNames.SKULL)
            basic.pause(500)
            basic.show_number(punkty)
            rysuj_menu()
            return

        for segment in waz:
            if segment[0] == nx and segment[1] == ny:
                tryb = "MENU"
                music.play(music.tone_playable(220, music.beat(BeatFraction.QUARTER)),
                    music.PlaybackMode.IN_BACKGROUND)
                basic.show_icon(IconNames.SKULL)
                basic.pause(500)
                basic.show_number(punkty)
                rysuj_menu()
                return

        waz.insert(0, [nx, ny])
        if nx == jedzenie[0] and ny == jedzenie[1]:
            punkty += 1
            music.play(music.tone_playable(988, music.beat(BeatFraction.SIXTEENTH)),
                music.PlaybackMode.IN_BACKGROUND)
            losuj_jedzenie()
        else:
            waz.pop()

        rysuj_snake()
        basic.pause(400)
basic.forever(on_forever)

rysuj_menu()
