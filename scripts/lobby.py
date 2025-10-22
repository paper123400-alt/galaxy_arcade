from tkinter import Tk,PhotoImage
from tkinter import *
from PIL import Image, ImageTk
import os
import csv
import time
import in_game
import pygame
import stage2_indev

global stage
stage = 1

global level,exp,Coins,stages,plane2,Maxexp,plane3 # 데이터 (레벨,경험치,코인 등등)
level = 1
exp = 0
Coins = 0
stages = 1
Maxexp = 25
plane2 = 0
user_id = ""
plane3 = 0

global plane2_equip
plane2_equip = False

global plane3_equip
plane3_equip = False


def get_info(Coin,ExP):
    global Coins, exp, level, Maxexp, user_id, main, level_value
    Coins = Coin
    exp = ExP

    if exp >= Maxexp:
        Maxexp * 1.15
        exp = 0
        level += 1
    save_user_data(user_id)
    print(stages)
    level_value.set(f"레벨: {level} ({exp:.0f}/{Maxexp:.0f})")

    main.update()
def stg_1(): # 스테이지 1 호출 해주는 함수
    intro_music.stop()
    in_game.open_stage1(stage_window,Coins,level,exp,plane2,plane2_equip,plane3_equip, on_exit=get_info)
    pygame.init()

def stg_2():
    intro_music.stop()
    stage2_indev.open_stage2(stage_window,Coins,level,exp,plane2,plane2_equip,plane3_equip, on_exit=get_info)
    pygame.init()

def stage_choice(): # 스테이지 선택하는 창 띄워주는 함수
    global stage_window
    stage_window = Tk()
    stage_window.geometry("600x400+100+100")
    stage_window.title("stage")
    stage_window.config(bg=color2)

    stage_window.resizable(False,False)
    choice_text = Label(stage_window,text="스테이지 선택",font=("맑은 고딕",20),bg=color2,fg=color)
    choice_text.place(x=220,y=20)
    
    global stage2
    global stage3
    stage2 = False
    stage3 = False

    stage1_button = Button(stage_window,text="스테이지 1",width=15,height=2,bg=color,fg="green",cursor="hand2",command=stg_1)
    stage1_button.place(x=180,y=100)

    stage2_button = Button(stage_window,text="스테이지 2",width=15,height=2,bg=color,fg="green",cursor="hand2",command=stg_2)
    stage2_button.place(x=310,y=100)


    stage2_button.config(text="스테이지 2",fg="green")
    
    stage_window.mainloop()
    
def on_mouse(event): #이미지 라벨 속성
    sign_in.config(text="계정 만들기",fg=color2)
    sign_in.place(x=270,y=300)
def leave_mouse(event): #이미지 라벨 속성
    sign_in.config(text="계정이 없으신가요?",fg="blue")
    sign_in.place(x=240,y=300)

def clicked(click): # 회원가입 창 띄우기
        
        global window2

        window2 = Tk()
        window2.title("sign in")

        window2.geometry("400x600+100+100")
        window2.resizable(False,False)
        window2.config(bg="white")

        global s_textbox, s_textbox2, s_button1, s_button2, s_error

        global s_textbox
        global s_textbox2

        s_text1 = Label(window2,text="계정 생성",font=("맑은 고딕",30),bg=color,fg=color2)
        s_text1.place(x=115,y=40)

        s_textbox = Entry(window2,width=30,bg=color)
        s_textbox.place(x=100,y=170)

        s_textbox2 = Entry(window2,width=30,bg=color,show="*")
        s_textbox2.place(x=100,y=220)

        s_text2 = Label(window2,text="아이디",font=("맑은 고딕",10),bg=color,fg=color2)
        s_text2.place(x=50,y=170)

        s_text3 = Label(window2,text="비밀번호",font=("맑은 고딕",10),bg=color,fg=color2)
        s_text3.place(x=40,y=220)

        global s_button1
        s_button1 = Button(window2,text="회원가입",width=10,height=1,bg="white",cursor="hand2",command=SIGN_IN)
        s_button1.place(x=150,y=280)
        global s_button2
        s_button2 = Button(window2,text="*",width=2,height=1,bg="white",fg="green",cursor="hand2",command=show_change)
        s_button2.place(x=330,y=220)

        global s_error
        s_error = Label(window2,text="",font=("맑은 고딕",10),bg=color,fg="red")
        s_error.place(x=70,y=250)
        window2.mainloop()

def check_user(user_id, user_password):
    global level, exp, Coins, stages, plane2, Maxexp  
    if not os.path.exists("user.csv"):
        return False
    with open("user.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == user_id and row[1] == user_password:
                level = int(row[2]) if len(row) > 2 else 1
                exp = float(row[3]) if len(row) > 3 else 0
                Coins = int(row[4]) if len(row) > 4 else 0
                stages = int(row[5]) if len(row) > 5 else 1
                plane2 = int(row[6]) if len(row) > 6 else 0
                Maxexp = float(row[7]) if len(row) > 7 else 25
                plane3 = int(row[8]) if len(row) > 8 else 0
                print(f"[불러오기 완료] 레벨: {level}, 경험치: {exp}, 코인: {Coins}, 스테이지: {stages}, 미사일 #1: {plane2}, 레벨업 경험치: {Maxexp}, 미사일 #2: {plane3}")
                global plane2_item
                if plane2 == 1:
                    plane2_item = False
                else:
                    plane2_item = True
                return True
    return False


def login(): #게임 로비 실행
    global user_id
    user_id = textbox.get()
    user_password = textbox2.get()
    if check_user(user_id,user_password) == True:
        error.config(text="로그인 성공! 게임을 불러오는중...",fg="blue")
        def open_main():
            window.destroy()
            global main
            main = Tk()
            main.geometry("920x560+100+100")
            main.resizable(False,False)

            main.title("Main")
            icon2 = PhotoImage(file="transparent_red_plane_idle.gif")
            main.iconphoto(False,icon2)
            main.config(bg=color2)
            m_text = Label(main,text="게임을 불러오는중...",font=("맑은 고딕",12),bg=color2,fg=color)
            def loading(): # 로딩
                def Intro(): # 인트로
                    def lobby(): #로비
                        def shop(): #상점
                            global Coins, plane2 
                            shop_window = Toplevel()
                            shop_window.title("Shop")
                            shop_window.geometry("500x500+100+100")
                            shop_window.resizable(False, False)
                            shop_window.config(bg=color2)

                            global bomb_labelimg
                            bomb_img = Image.open("img/laser.png")
                            bomb_labelimg = ImageTk.PhotoImage(bomb_img)

                            global b_bomb
                            b_bomb = Image.open("img/bomb_blue.png")
                            b_bombimg = ImageTk.PhotoImage(b_bomb)

                            global blue_plane
                            blue_plane = Image.open("img/plane_blue.png")
                            blue_planeimg = ImageTk.PhotoImage(blue_plane)

                            global purple_plane
                            purple_plane = Image.open("img/plane_purple.png")
                            purple_planeimg = ImageTk.PhotoImage(purple_plane)

                            title_text = Label(shop_window, text="상점", font=("맑은 고딕", 20), bg=color2, fg=color)
                            title_text.pack()

                            coin_var = StringVar(master=shop_window, value=f"코인: {Coins}")
                            Coin_text = Label(shop_window, textvariable=coin_var, font=("Arial", 20), bg=color2,fg=color)
                            Coin_text.place(x=350, y=5)


                            plane2_button = Button(shop_window, text="미사일 (구매하기 | $100)", bg="white")
                            plane2_button.place(x=65,y=200)

                            plane3_button = Button(shop_window, text="미사일_블루 (장착하기)", bg="purple",fg=color)
                            plane3_button.place(x=320,y=200)

                            plane4_button = Button(shop_window, text="비행기_블루 (장착하기)", bg="purple",fg=color)
                            plane4_button.place(x=55,y=410)

                            plane5_button = Button(shop_window, text="비행기_보라색 (장착하기)", bg="purple",fg=color)
                            plane5_button.place(x=330,y=410)

                            bomb_label = Label(shop_window,text= "",image=bomb_labelimg,bg="purple")
                            bomb_label.image = bomb_labelimg
                            bomb_label.place(x=75,y=110)

                            b_bomblabel = Label(shop_window,text= "",image=b_bombimg,bg="purple")
                            b_bombimg.image = b_bombimg
                            b_bomblabel.place(x=370,y=110)

                            blueplane_label = Label(shop_window,text= "",image=blue_planeimg,bg="purple")
                            blueplane_label.image = blue_planeimg
                            blueplane_label.place(x=75,y=310)

                            purplelane_label = Label(shop_window,text= "",image=purple_planeimg,bg="purple")
                            purplelane_label.image = purple_planeimg
                            purplelane_label.place(x=370,y=310)

                            def update_button_text():
                                if plane2 == 0:
                                    plane2_button.config(text="미사일 (구매하기 | $100)", fg=color,bg="purple", state="normal", command=buy)
                                elif plane2 >= 1:
                                    if plane2_equip:
                                        plane2_button.config(text="미사일 (장착 해제)", fg=color,bg="green", state="normal", command=toggle_equip)
                                        plane2_button.place(x=60,y=200)
                                    else:
                                        plane2_button.config(text="미사일 (장착하기)", fg=color,bg="purple", state="normal", command=toggle_equip)
                                        plane2_button.place(x=60,y=200)

                                # if plane3 == 0: 이후 추가할 예정
                                #     plane3_button.config(text="미사일_블루 (구매하기 | $500)", fg=color,bg="purple", state="normal", command=buy2)
                                # elif plane3 >= 1:
                                #     if plane3_equip:
                                #         plane3_button.config(text="미사일_블루 (장착 해제)", fg=color,bg="green", state="normal", command=toggle_equip2)
                                #         plane3_button.place(x=320,y=200)
                                #     else:
                                #         plane3_button.config(text="미사일_블루 (장착하기)", fg=color,bg="purple", state="normal", command=toggle_equip2)
                                #         plane3_button.place(x=320,y=200)
                            
                            def buy():
                                global Coins, plane2
                                if plane2 == 1:
                                    print("이미 구매 완료된 상품입니다.")
                                    return
                                if Coins < 100:
                                    print("코인이 부족합니다.")
                                    return

                                # 구매 성공 처리
                                Coins -= 100
                                plane2 = 1  # 구매 완료 상태
                                save_user_data(user_id)
                                coin_var.set(f"코인: {Coins}")

                                plane2_button.config(text="비행기 #1 (구매 완료)", state="disabled", fg="gray")

                                print(f"비행기 구매 완료! plane2 = {plane2}, 남은 코인: {Coins}")

                                update_button_text()

                            plane2_button.config(command=buy)

                            def buy2():
                                global Coins, plane3
                                if plane3 == 1:
                                    print("이미 구매 완료된 상품입니다.")
                                    return
                                if Coins < 500:
                                    print("코인이 부족합니다.")
                                    return

                                # 구매 성공 처리
                                Coins -= 500
                                plane3 = 1  # 구매 완료 상태
                                save_user_data(user_id)
                                coin_var.set(f"코인: {Coins}")

                                plane2_button.config(text="비행기 #1 (구매 완료)", state="disabled", fg="gray")

                                print(f"비행기 구매 완료! plane2 = {plane3}, 남은 코인: {Coins}")

                                update_button_text()

                            def toggle_equip():
                                global plane2_equip
                                plane2_equip = not plane2_equip  # True ↔ False 전환
                                if plane2_equip:
                                    print("비행기 #1 장착 완료 ")
                                else:
                                    print("비행기 #1 장착 해제 ")
                                update_button_text()
                            
                            update_button_text()

                            def toggle_equip2():
                                global plane3_equip
                                plane3_equip = not plane3_equip  # True ↔ False 전환
                                if plane3_equip:
                                    print("비행기 #2 장착 완료 ")
                                else:
                                    print("비행기 #2 장착 해제 ")
                                update_button_text()
                            
                            update_button_text()


                        game_text.place(x=250,y=90)
                        m_button.destroy()
                        info.destroy()
                        l_button = Button(main,text="게임 시작",width=15,height=2,bg="purple",cursor="hand2",command=stage_choice)
                        l_button.place(x=400,y=350)
                        
                        l_button2 = Button(main,text="상점",width=15,height=2,bg="purple",cursor="hand2",command=shop)
                        l_button2.place(x=550,y=350)

                        l_button3 = Button(main,text="스테이지",width=15,height=2,bg="purple",cursor="hand2")
                        l_button3.place(x=250,y=350)
                    pygame.init()
                    global intro_music
                    intro_music = pygame.mixer.Sound("sound/Galaxy Arcade Main Theme_Intro.MP3")
                    intro_music.play(loops=-1)

                    canvas = Canvas(main, width=920, height=560, bg="black", highlightthickness=0)
                    canvas.place(x=0, y=0)

                    stars = []
                    import random

                    for _ in range(80): 
                        x = random.randint(0, 920)
                        y = random.randint(0, 560)
                        size = random.randint(1, 3)
                        star = canvas.create_rectangle(x, y, x+size, y+size, fill="white", outline="white")
                        stars.append(star)

                    def twinkle():
                        for star in stars:
                            if random.random() < 0.1:  
                                canvas.itemconfigure(star, state="hidden")
                            else:
                                canvas.itemconfigure(star, state="normal")
                        main.after(200, twinkle)  

                    twinkle()

                    gm_img = Image.open("img/game_logo.png")
                    game_img = ImageTk.PhotoImage(gm_img)
                    m_text.config(text="")
                    m_text.place(x=0,y=0)

                    game_text = Label(main,image=game_img,bg=color2)
                    game_text.place(x=250,y=60)

                    game_text.image = game_img 
                    m_button = Button(main,text="플레이",width=15,height=2,bg="purple",cursor="hand2",command=lobby)
                    m_button.place(x=400,y=230)

                    info = Button(main,text="게임 설명",width=15,height=2,bg="purple",cursor="hand2")
                    info.place(x=400,y=290)

                    #global textbox_c
                    user_name = StringVar(master=main, value=f"{user_id}")

                    user_text = Label(main,textvariable=user_name,bg=color2,fg=color,font=("맑은 고딕",15))
                    user_text.place(x=40,y=0)
                    global level_value
                    level_value = StringVar(master=main, value=f"레벨: {level} ({exp:.0f}/{Maxexp:.0f})")

                    level_text = Label(main,textvariable=level_value,bg=color2,fg=color,font=("맑은 고딕",15))
                    level_text.place(x=40,y=30)
                m_text.config(text="완료!")
                m_text.place(x=440,y=260)
                main.after(2000,Intro)
                    
            main.after(3000,loading)
            m_text.place(x=400,y=260)
            main.mainloop()
        window.after(2000, open_main)
        

    elif user_id == "" or user_password == "":
        error.config(text="계정 정보를 입력해 주세요.")
        error.place(x=140,y=225)
    else:
        error.config(text="계정 정보가 일치하지 않습니다.")

def save_user(user_id1,user_password1,level,Coins): #유저 정보 추가
    with open("user.csv",mode="a",newline="",encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([user_id1,user_password1,level,exp,Coins,stages,plane2,Maxexp,plane3])

def save_user_data(user_id):
    global level, exp, Coins, stages, plane2, Maxexp, plane3

    if not os.path.exists("user.csv"):
        return

    lines = []
    with open("user.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == user_id:
                row = [user_id, row[1], level, exp, Coins, stages, plane2, Maxexp, plane3]
            lines.append(row)

    with open("user.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(lines)

    print(f"[저장 완료] {user_id}의 데이터 저장됨.")


def add_user(userid): #회원가입 아이디 중복 검사
    if not os.path.exists("user.csv"):
        return False
    with open("user.csv", mode="r",encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] != userid:
                print("정상(회원가입 완료됨)")
                return True
            else:
                print("아이디 동일함")
                return False

def SIGN_IN(): # 회원가입
    user_id = s_textbox.get()
    user_password = s_textbox2.get()
    if add_user(user_id) == False:
        s_error.config(text="이미 존재하는 아이디 입니다.")
    elif user_id == "" or user_password == "":
        s_error.config(text="계정 정보를 입력해 주세요.")
    elif add_user(user_id) == True:
        save_user(user_id,user_password,level,Coins)
        s_error.config(text="회원가입 성공!",fg="blue")
        s_error.place(x=90,y=250)
        s_button1.destroy()
        def close():
            window2.destroy()
        s_error.place(x=60,y=250)
        window2.after(2500,close)

def show_change(): #버튼 속성
    entry = s_textbox2
    button = s_button2
    current = entry.cget("show")
    if current == "*":
        entry.config(show="")
        button.config(fg="red")
    if current == "":
        entry.config(show="*")
        button.config(fg="green")
s_LOGIN = True

global color
global color2

color = "white"
color2 = "black"

global window
window = Tk()
window.title("login")
icon = PhotoImage(file="transparent_red_plane_idle.gif")
window.iconphoto(False,icon)

window.geometry("600x400+100+100")
window.resizable(False,False)

logintext_img = Image.open("img/login_text.png")
login_img = ImageTk.PhotoImage(logintext_img)

loginbutton_img = Image.open("img/login_button2.png")
loginbutton = ImageTk.PhotoImage(loginbutton_img)

loginbutton_img2 = Image.open("img/login_button_push.png")
loginbutton2 = ImageTk.PhotoImage(loginbutton_img2)

loginbutton_img3 = Image.open("img/login_button_idle.png")
loginbutton3 = ImageTk.PhotoImage(loginbutton_img3)

logo = Image.open("img/login_logo.png")
logo_img = ImageTk.PhotoImage(logo)


text2 = Label(window,text="아이디",font=("맑은 고딕",10),bg=color,fg=color2)
text2.place(x=155,y=170)

text3 = Label(window,text="비밀번호",font=("맑은 고딕",10),bg=color,fg=color2)
text3.place(x=145,y=200)

button1 = Button(window,bg=color,image=loginbutton,bd=0,cursor="hand2",command=login)
button1.place(x=275,y=250)

sign_in = Label(window,text="계정이 없으신가요?",font=("맑은 고딕",12,"underline"),bg=color,fg="blue",cursor="hand2")
sign_in.place(x=240,y=300)

textbox = Entry(window,width=30,bg=color)
textbox.place(x=205,y=170)

global textbox_c
textbox_c = textbox.get()

textbox2 = Entry(window,width=30,bg=color,show="*")
textbox2.place(x=205,y=200)

text4 = Label(window,bg=color,image=logo_img)
text4.place(x=60,y=10)

error = Label(window,text="",font=("맑은 고딕",10),bg=color,fg="red")
error.place(x=170,y=225)

sign_in.bind("<Enter>",on_mouse)
sign_in.bind("<Leave>",leave_mouse)

sign_in.bind("<Button-1>",clicked)


window.configure(bg=color)

window.mainloop()
