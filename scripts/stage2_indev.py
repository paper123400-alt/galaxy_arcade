

def open_stage2(stage_window,Coins,level,exp,plane2,plane2_equip,plane3_equip, on_exit):  # 스테이지 1 열림
    global bossX,bossY,bossDx,bossDy,boss_health,boss_alive
    bossX = 300
    bossY = 100
    bossDx = 0.4  # 이동 속도
    bossDy = 0
    boss_health = 100
    boss_alive = True

    global Coins2,exp2
    Coins2 = Coins
    exp2 = exp

    import pygame
    import random

    pygame.init()

    print(plane2_equip)

    def show_wave_text():
        color = (255, 0, 0) if wave == 3 else (255, 255, 255)
        display.fill((0,0,0))
        new_wavetext = myfont.render(f"Wave {wave}", True, color)
        display.blit(new_wavetext, (350, 250))
        pygame.display.update()
        pygame.time.wait(1500)
        
        for i in range(ailenNumber):
            ailenX.append(random.randint(0, 750))
            ailenY.append(random.randint(0, 350))
            ailenDx.append(0.1)
            ailenDy.append(0.01)
            ailen_health.append(3)
            draw_healthbar(ailenX[i], ailenY[i] - 10, ailen_health[i], 3)

    def show_stage_text():
        new_wavetext = myfont.render(f"stage2 - Moon", True, (255, 255, 255))
        display.blit(new_wavetext, (310, 250))
        pygame.display.update()
        pygame.time.wait(2000)
        map = pygame.image.load("img/moon.gif")
        display.blit(map,(0,0))

    def game_over():
        display.fill((0,0,0))
        total_coin = score * 2
        total_exp = score * 1.25
        over_text = myfont.render(f"Game Over",True,(255, 255, 255))
        display.blit(over_text, (350,150))
        pygame.display.update()
        pygame.time.wait(1500)
        totalscore = myfont.render(f'Score : {score}', True, (255, 255, 255))
        display.blit(totalscore, (350,250))
        pygame.display.update()
        pygame.time.wait(500)
        totalcoin = myfont.render(f'Coin + {score * 2}', True, (255, 255, 255))
        display.blit(totalcoin, (350,300))
        pygame.display.update()
        pygame.time.wait(500)
        totalwave = myfont.render(f'Wave : {wave}', True, (255, 255, 255))
        display.blit(totalwave, (350,350))

        global Coins2,exp2
        Coins2 += total_coin
        exp2 += total_exp


        on_exit(Coins2,exp2)
        
        pygame.display.update()
        pygame.time.wait(3000)

        global running
        running = False

    def game_clear():
        total_coin = score * 2
        total_exp = score * 1.25
        over_text = myfont.render(f"Game clear!",True,(255, 255, 255))
        display.blit(over_text, (350,150))
        pygame.display.update()
        pygame.time.wait(1500)
        totalscore = myfont.render(f'Score : {score}', True, (255, 255, 255))
        display.blit(totalscore, (350,250))
        pygame.display.update()
        pygame.time.wait(500)
        totalcoin = myfont.render(f'Coin + {score * 2}', True, (255, 255, 255))
        display.blit(totalcoin, (350,300))
        pygame.display.update()
        pygame.time.wait(500)
        totalwave = myfont.render(f'Wave : {wave}', True, (255, 255, 255))
        display.blit(totalwave, (350,350))

        global Coins2,exp2
        Coins2 += total_coin
        exp2 += total_exp


        on_exit(Coins2,exp2)
        
        pygame.display.update()
        pygame.time.wait(3000)

        global running
        running = False

    pygame.init()
    stage_window.destroy()

    global current_bullet,max_bullet,reloading,reloading_time,reload_start_time
    current_bullet = 25
    max_bullet = 150
    reloading = False
    reloading_time = 3000
    reload_start_time = 0

    global bomb
    bomb = 50

    hit = pygame.mixer.Sound("sound/8-bit explode.MP3")
    fire = pygame.mixer.Sound("sound/8-bit laser.MP3")
    bomb_sfx = pygame.mixer.Sound("sound/8-bit bomb.MP3")

    display = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Game_stage1")
    myfont = pygame.font.SysFont('Comic Sans MS', 30)

    wave = 1
    score = 0
    health = 5

    map = pygame.image.load("img/moon.gif")
    display.blit(map,(0,0))

    plane = pygame.image.load("img/transparent_red_plane_going.png")
    planeX, planeY, planeDx, planeDy = 400, 520, 0, 0

    ailen = pygame.image.load("img/plane2.png")
    ailenX, ailenY, ailenDx, ailenDy, ailen_health = [], [], [], [], []
    ailenNumber = 10

    for i in range(ailenNumber):
        ailenX.append(random.randint(0, 750))
        ailenY.append(random.randint(0, 350))
        ailenDx.append(0.1)
        ailenDy.append(0.01)
        ailen_health.append(3)

    bullet = pygame.image.load("img/bullet_re.png")
    bulletX, bulletY = [], []
    bulletDy = 1

    a_bullet = pygame.image.load("img/bomb.png")
    a_bulletX, a_bulletY = [], []
    a_bulletDy = 0.1

    if plane2_equip == True:
        bullet2 = pygame.image.load("img/bomb.png")
        bullet2X, bullet2Y = [], []
        bullet2Dy = 2

    if plane3_equip == True:
        bullet3 = pygame.image.load("img/bomb2.png")
        bullet3X, bullet3Y = [], []
        bullet3Dy = 2

    def fire_bullet(x, y):
        display.blit(bullet, (x, y))
        
    def fire_bomb(x, y):
        display.blit(bullet2, (x, y))

    def fire_bluebomb(x, y):
        display.blit(bullet3, (x, y))

    def isCollision(x1, y1, x2, y2, w, h):
        rect1 = pygame.Rect(x1, y1, w, h)
        rect2 = pygame.Rect(x2, y2, w, h)
        return rect1.colliderect(rect2)

    def draw_healthbar(x, y, hp, max_hp, width=40, height=5):
        ratio = hp / max_hp
        x += 22
        y += 15
        pygame.draw.rect(display, (255, 0, 0), (x, y, width, height))
        pygame.draw.rect(display, (0, 255, 0), (x, y, int(width * ratio), height))

    show_stage_text()

    global running
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w:
                    planeDy = -0.5
                if event.key == pygame.K_s:
                    planeDy = 0.5
                if event.key == pygame.K_d:
                    planeDx = 0.5
                if event.key == pygame.K_a:
                    planeDx = -0.5
                if event.key == pygame.K_SPACE:
                    if current_bullet > 0:
                        current_bullet -= 1
                        bulletX.append(planeX + 16)
                        bulletY.append(planeY)
                        fire.play()
                        plane = pygame.image.load("img/transparent_red_plane_fire1.png" if random.randint(0, 1) else "img/transparent_red_plane_fire2.png")
                    if current_bullet == 0 and max_bullet > 0:
                        print("재장전중..")
                        reload_start_time = pygame.time.get_ticks
                        reloading = True
                        current_bullet += 25
                        max_bullet -= 25
                if plane2_equip == True and event.key == pygame.K_x and bomb > 0:
                    bomb -= 1
                    bomb_sfx.play()
                    bullet2X.append(planeX + 16)
                    bullet2Y.append(planeY)
            if event.type == pygame.KEYUP:
                if event.key in [pygame.K_d, pygame.K_a, pygame.K_w, pygame.K_s]:
                    planeDx = 0
                    planeDy = 0
                if event.key == pygame.K_SPACE:
                    plane = pygame.image.load("img/transparent_red_plane_going.png")

        planeX += planeDx
        planeX = max(0, min(planeX, 750))
        planeY += planeDy
        planeY = max(0, min(planeY, 550))

        display.blit(map,(0, 0))

        # 외계인 움직임
        for i in range(len(ailenX) - 1, -1, -1):  # 역순으로 반복
            ailenY[i] += ailenDy[i]

            # 외계인이 화면 밖으로 나가면 해당 개체 삭제
            if ailenY[i] >= 550 or ailenX[i] <= 0 or ailenX[i] >= 800:
                del ailenX[i]
                del ailenY[i]
                del ailenDx[i]
                del ailenDy[i]
                del ailen_health[i]

                ailenNumber -= 1
                if wave == 1 and ailenNumber == 0 and ailen_health == 0: # 스테이지 2
                    wave += 1
                    ailenNumber = 20
                    show_wave_text()
                if wave == 2 and ailenNumber == 0: # 스테이지 3
                    game_over()
                    
                continue  # 삭제 후 다음 외계인으로 이동

            # 외계인 공격 확률
            if random.randint(1, 10) == 1 and random.random() < 0.002:
                a_bulletX.append(ailenX[i] + 16)
                a_bulletY.append(ailenY[i])

            # 외계인 표시
            display.blit(ailen, (ailenX[i], ailenY[i]))
            draw_healthbar(ailenX[i], ailenY[i] - 5, ailen_health[i], 3)


        ailenNumber = len(ailenX)

        if wave == 3 and boss_alive:
            bossX += bossDx
            if bossX <= 0 or bossX + 200 >= 800:
                bossDx = -bossDx
            display.blit(ailen, (bossX, bossY))
            draw_healthbar(bossX, bossY - 10, boss_health, 100, 200, 10)
            if random.random() < 0.001:
                a_bulletX.append(bossX + 100)
                a_bulletY.append(bossY + 180)

        # 총알 처리
        for j in range(len(bulletX) - 1, -1, -1):
            fire_bullet(bulletX[j], bulletY[j])
            bulletY[j] -= bulletDy

            if bulletY[j] <= 0:
                del bulletX[j]
                del bulletY[j]
                continue

            hit_enemy = -1

            for i in range(ailenNumber):
                if isCollision(ailenX[i], ailenY[i], bulletX[j], bulletY[j], 42, 50):
                    hit.play()
                    ailenNumber -= 1
                    ailen_health[i] -= 1
                    print(ailen_health)
                    if wave == 1 and ailenNumber == 0 and ailen_health <= [0]:
                        wave += 1
                        ailenNumber = 15
                        show_wave_text()
                    if wave == 2 and ailenNumber == 0 and ailen_health <= [0]: # 스테이지 3
                        ailenNumber = 0
                        wave += 1
                        show_wave_text()
                        bossX = 300
                        bossY = 100
                        bossDx = 0.2
                        bossDy = 0
                        boss_health = 100
                        boss_alive = True
                        ailen = pygame.transform.scale(ailen, (200, 200))
                        
                        health_text = myfont.render(f'Boss :{ailen_health}/100', True, (255, 255, 255))
                        display.blit(health_text, (250, 20))
                        pygame.display.update()
                    del bulletX[j]
                    del bulletY[j]
                    if ailen_health[i] <= 0:
                        score += 1
                        hit_enemy = i
                        break
                    break

            if hit_enemy != -1:
                del ailenX[hit_enemy]
                del ailenY[hit_enemy]
                del ailenDx[hit_enemy]
                del ailenDy[hit_enemy]
                del ailen_health[hit_enemy]

            elif wave == 3 and boss_alive:
                boss_width, boss_height = 200, 200

                if isCollision(bossX, bossY, bulletX[j], bulletY[j], boss_width, boss_height):
                    hit.play()
                    boss_health -= 1
                    if wave == 1 and ailenNumber == 0 and ailen_health <= [0]:
                        wave += 1
                        ailenNumber = 15
                        show_wave_text()
                    if wave == 2 and ailenNumber == 0 and ailen_health <= [0]: # 스테이지 3
                        ailenNumber = 0
                        wave += 1
                        show_wave_text()
                        bossX = 300
                        bossY = 100
                        bossDx = 0.2
                        bossDy = 0
                        boss_health = 100
                        boss_alive = True
                        ailen = pygame.transform.scale(ailen, (200, 200))
                    del bulletX[j]
                    del bulletY[j]

                    if boss_health <= 0:
                        boss_alive = False
                        score += 10  
                        game_clear()  
                    break

        if plane2_equip:
            for j in range(len(bullet2X) - 1, -1, -1):
                fire_bomb(bullet2X[j], bullet2Y[j])
                bullet2Y[j] -= bullet2Dy

                # 미사일이 화면 밖으로 나가면 삭제
                if bullet2Y[j] <= 0:
                    del bullet2X[j]
                    del bullet2Y[j]
                    continue

                hit_enemy = -1

                # 외계인 충돌 체크
                for i in range(ailenNumber):
                    if isCollision(ailenX[i], ailenY[i], bullet2X[j], bullet2Y[j], 42, 50):
                        print(ailenNumber)
                        hit.play()
                        ailenNumber -= 1
                        ailen_health[i] -= 2
                        del bullet2X[j]
                        del bullet2Y[j]
                        if wave == 1 and ailenNumber == 0 and ailen_health <= [0]:
                            wave += 1
                            ailenNumber = 15
                            show_wave_text()
                        if wave == 2 and ailenNumber == 0 and ailen_health <= [0]: # 스테이지 3
                            ailenNumber = 0
                            wave += 1
                            show_wave_text()
                            bossX = 300
                            bossY = 100
                            bossDx = 0.2
                            bossDy = 0
                            boss_health = 100
                            boss_alive = True
                            ailen = pygame.transform.scale(ailen, (200, 200))
                            
                            health_text = myfont.render(f'Boss :{ailen_health}/100', True, (255, 255, 255))
                            display.blit(health_text, (250, 20))
                            pygame.display.update()
                        if ailen_health[i] <= 0:
                            score += 1  
                            hit_enemy = i
                        break

                # 죽은 외계인 제거
                if hit_enemy != -1:
                    del ailenX[hit_enemy]
                    del ailenY[hit_enemy]
                    del ailenDx[hit_enemy]
                    del ailenDy[hit_enemy]
                    del ailen_health[hit_enemy]
                    ailenNumber -= 1
                    continue

        if plane2_equip:
            if wave == 3 and boss_alive:
                boss_width, boss_height = 200, 200
        
                for j in range(len(bullet2X) - 1, -1, -1):
                    if isCollision(bossX, bossY, bullet2X[j], bullet2Y[j], boss_width, boss_height):
                        hit.play()
                        boss_health -= 2
                        del bullet2X[j]
                        del bullet2Y[j]
                        if boss_health <= 0:
                            boss_alive = False
                            score += 20
                            game_clear()
                        break
        
        if plane3_equip: #미사일_블루
            for j in range(len(bullet3X) - 1, -1, -1):
                fire_bluebomb(bullet3X[j], bullet3Y[j])
                bullet3Y[j] -= bullet3Dy

                # 미사일이 화면 밖으로 나가면 삭제
                if bullet3Y[j] <= 0:
                    del bullet3X[j]
                    del bullet3Y[j]
                    continue

                hit_enemy = -1

                # 외계인 충돌 체크
                for i in range(ailenNumber):
                    if isCollision(ailenX[i], ailenY[i], bullet3X[j], bullet3[j], 42, 50):
                        print(ailenNumber)
                        hit.play()
                        ailenNumber -= 1
                        ailen_health[i] -= 2
                        del bullet3X[j]
                        del bullet3Y[j]
                        if wave == 1 and ailenNumber == 0 and ailen_health <= [0]:
                            wave += 1
                            ailenNumber = 15
                            show_wave_text()
                        if wave == 2 and ailenNumber == 0 and ailen_health <= [0]: # 스테이지 3
                            ailenNumber = 0
                            wave += 1
                            show_wave_text()
                            bossX = 300
                            bossY = 100
                            bossDx = 0.2
                            bossDy = 0
                            boss_health = 100
                            boss_alive = True
                            ailen = pygame.transform.scale(ailen, (200, 200))
                            
                            health_text = myfont.render(f'Boss :{ailen_health}/100', True, (255, 255, 255))
                            display.blit(health_text, (250, 20))
                            pygame.display.update()
                        if ailen_health[i] <= 0:
                            score += 1  
                            hit_enemy = i
                        break

                # 죽은 외계인 제거
                if hit_enemy != -1:
                    del ailenX[hit_enemy]
                    del ailenY[hit_enemy]
                    del ailenDx[hit_enemy]
                    del ailenDy[hit_enemy]
                    del ailen_health[hit_enemy]
                    ailenNumber -= 1
                    continue

        if plane3_equip: #미사일_블루
            if wave == 3 and boss_alive:
                boss_width, boss_height = 200, 200
        
                for j in range(len(bullet3X) - 1, -1, -1):
                    if isCollision(bossX, bossY, bullet3X[j], bullet3Y[j], boss_width, boss_height):
                        hit.play()
                        boss_health -= 2
                        del bullet3X[j]
                        del bullet3Y[j]
                        if boss_health <= 0:
                            boss_alive = False
                            score += 20
                            game_clear()
                        break


        # 적 총알 처리
        for j in range(len(a_bulletX) - 1, -1, -1):
            a_bulletY[j] += a_bulletDy
            if a_bulletY[j] > 600:
                del a_bulletX[j]
                del a_bulletY[j]
                continue

            if isCollision(planeX, planeY, a_bulletX[j], a_bulletY[j], 32, 32):
                health -= 1
                del a_bulletX[j]
                del a_bulletY[j]
                if health <= 0:
                    game_over()
                continue

            display.blit(a_bullet, (a_bulletX[j], a_bulletY[j]))

        display.blit(plane, (planeX, planeY))
        draw_healthbar(planeX, planeY + 60, health, 5, 60, 8)

        # UI
        scoretext = myfont.render(f'Score : {score}', True, (255, 255, 255))
        display.blit(scoretext, (10, 0))

        wavetext = myfont.render(f'Wave : {wave}/3', True, (255, 255, 255))
        display.blit(wavetext, (170, 0))

        enemytext = myfont.render(f'enemy left : {ailenNumber}', True, (255, 255, 255))
        display.blit(enemytext, (500, 0))

        bullet_text = myfont.render(f'{current_bullet}/{max_bullet}', True, (255, 255, 255))
        display.blit(bullet_text, (680,550))

        if plane2_equip == True:
            missile_text = myfont.render(f'Missile: {bomb}', True, (255, 255, 255))
            display.blit(missile_text, (30, 550))

        pygame.display.update()


    pygame.quit()
