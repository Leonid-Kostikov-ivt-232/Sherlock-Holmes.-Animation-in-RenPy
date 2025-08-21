# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
#define e = Character('Эйлин', color="#c8ffc8")

# Вместо использования оператора image можете просто
# складывать все ваши файлы изображений в папку images.
# Например, сцену bg room можно вызвать файлом "bg room.png",
# а eileen happy — "eileen happy.webp", и тогда они появятся в игре.


init python:
    d_xpos = 10
    d_ypos = 266
    direction = 'right'


# Анимация персонажа "Шерлок Холмс (вправо)"
image sherlock_holmes_h:
    'h1'
    pause 0.2
    'h2'
    pause 0.2
    'h3'
    pause 0.2
    'h4'
    pause 0.2
    'h5'
    pause 0.2
    'h6'
    pause 0.2
    'h7'
    pause 0.2
    "h8"
    pause 0.2
    'h9'
    pause 0.2
    'h10'
    pause 0.2
    'h11'
    pause 0.2
    'h12'
    pause 0.2
    'h13'
    pause 0.2
    'h14'
    pause 0.2
    repeat



# Анимация персонажа "Шерлок Холмс (влево)"
image sherlock_holmes_l:
    'l1'
    pause 0.2
    'l2'
    pause 0.2
    'l3'
    pause 0.2
    'l4'
    pause 0.2
    'l5'
    pause 0.2
    'l6'
    pause 0.2
    'l7'
    pause 0.2
    'l8'
    pause 0.2
    'l9'
    pause 0.2
    'l10'
    pause 0.2
    'l11'
    pause 0.2
    'l12'
    pause 0.2
    'l13'
    pause 0.2
    'l14'
    pause 0.2
    repeat


transform sherlock_holmes_transform: # Цикличное перемещение картинки Шерлока Холмса вправо-влево
    xalign 0.0 yalign 0.7
    linear 6.0 xalign 1.0
    pause 0.2
    linear 6.0 xalign 0.0
    pause 0.2
    repeat


# Движение вправо
transform move_right:
    xalign 0.0 yalign 0.7
    linear 8.0 xalign 1.0
    pause 0.2

# Движение влево
transform move_left:
    xalign 1.0 yalign 0.7
    linear 8.0 xalign 0.0
    pause 0.2



screen game_sherlock_holmes():

    #timer 4.0 action SetVariable('direction', 'left')
    
    if direction == "right":
        timer 8.0 action SetVariable("direction", 'left')
        add "sherlock_holmes_h" at move_right
        $ renpy.sound.play('sound1.ogg')
    else:
        timer 8.0 action SetVariable("direction", 'right')
        add "sherlock_holmes_l" at move_left
        $ renpy.sound.play('sound1.ogg')


# Игра начинается здесь:
label start:

    scene apte

    play music 'Vladimir_Dashkevich-V_kebe_(Sherlok_Holms_OST).mp3'

    call screen game_sherlock_holmes
