import pygame 
import random

#estados importantes - existem outros pelo código
funcionamento_motor = 'desligado'
funcionamento_esteira = 'desligado'
funcionamento_caldeira = 'desligado'
botao_ligado = 'on'
botao_desligado = 'off'
tela_atual = 'MOENDA'
animacao_ativa = False
caldeira_ativa = False
mostrar_texto = False
energia_ligada = False
arrastando_potencia = False
contador = 0
producao_inicial = 0
pressao_caldeira = 0
x_botao_potencia = 75
potencia = 20
particles = pygame.sprite.Group()

#posições cana - esteira
x_cana = 0
y_cana = 0

#cores principais
vermelho = (200,0,0)
vermelho_escuro = (100,0,0)
azul = (0,0,255)
azul_escuro = (0,0,180)
amarelo = (200,200,0)
amarelo_escuro = (100,100,0)
verde = (0,200,0)
verde_escuro = (0,100,0)
cinza = (100,100,100)
cinza_escuro = (80,80,80)
cinza_escuro2 = (30,30,30)
branco = (255,255,255)

#iniciando pygame e mixer
pygame.init()
pygame.mixer.init()

#rects dos 3 botões - Moenda
botao_ligado_rect = pygame.Rect(39,590,70,70)
botao_desligado_rect = pygame.Rect(289,590,70,70)
botao_shut_rect = pygame.Rect(165,590,70,70)

#rects dos 3 botões - Caldeira
botao_ligado_2_rect = pygame.Rect(70,160,70,70)
botao_desligado_2_rect = pygame.Rect(160,160,70,70)
botao_shut_2_rect = pygame.Rect(250,160,70,70)

#sons
motor1 = pygame.mixer.Sound('sons/motor1.mp3')
motor2 = pygame.mixer.Sound('sons/motor2.mp3')
motor2.set_volume(1.0)
som_on_off = pygame.mixer.Sound('sons/on.mp3')
som_shut = pygame.mixer.Sound('sons/shut.mp3')
eletricidade_som = pygame.mixer.Sound('sons/eletricidade.mp3')
eletricidade_som2 = pygame.mixer.Sound('sons/eletricidade2.mp3')
caldeira_som = pygame.mixer.Sound('sons/caldeira_som.mp3')

#fonte
fonte = pygame.font.SysFont('Arial', 24, bold=True)
fonte_pequena = pygame.font.SysFont('Arial', 20, bold= True)

#texto emergencia - p/ as duas telas
emergencia_text = fonte.render('MOTORES DESLIGADOS EM MODO DE EMERGÊNCIA', True, amarelo)

#função de desenho de motores e esteiras etc
def desenhar_motor(surface, x, y,cor_motor, cor_grades, cor_motor_borda):
    pygame.draw.rect(surface, cor_motor, (x, y, 150, 100), border_radius=10, width=0)      # motor corpo
    pygame.draw.rect(surface, cor_motor_borda, (x, y, 150, 100), border_radius=10, width=5)
    pygame.draw.rect(surface, cinza_escuro, (x + 150, y + 40, 30, 20), border_radius=0)   # motor rotor
    pygame.draw.rect(surface, cinza_escuro2, (x + 150, y + 40, 30, 20), width=5,border_radius=0)
    pygame.draw.line(surface, cor_grades, (x, y + 20), (x + 149, y + 20), width=5)         # grades1
    pygame.draw.line(surface, cor_grades, (x, y + 80), (x + 149, y + 80), width=5)         # grades2
    pygame.draw.line(surface, cor_grades, (x, y + 50), (x + 149, y + 50), width=5)         # grades3
    pygame.draw.rect(surface, cinza_escuro, (x, y + 100, 150, 30), border_radius=8)        # base motor
    pygame.draw.rect(surface, cinza_escuro2, (x, y + 100, 150, 30), width= 5,border_radius=8)

def desenhar_motor_cooler(surface, x, y,cor_motor, cor_grades, cor_motor_borda):
    pygame.draw.rect(surface, cor_motor, (x, y, 75, 50), border_radius=10, width=0)       # motor corpo
    pygame.draw.rect(surface, cor_motor_borda, (x, y, 75, 50), border_radius=10, width=5)
    pygame.draw.rect(surface, cinza_escuro, (x + 75, y + 20, 15, 10), border_radius=0)    # motor rotor
    pygame.draw.rect(surface, cinza_escuro2, (x + 75, y + 20, 15, 10), width=5,border_radius=0)
    pygame.draw.line(surface, cor_grades, (x, y + 10), (x + 74, y + 10), width=5)         # grades1
    pygame.draw.line(surface, cor_grades, (x, y + 40), (x + 74, y + 40), width=5)         # grades2
    pygame.draw.line(surface, cor_grades, (x, y + 25), (x + 74, y + 25), width=5)         # grades3
    pygame.draw.rect(surface, cinza_escuro, (x, y + 50, 75, 15), border_radius=8)         # base motor
    pygame.draw.rect(surface, cinza_escuro2, (x, y + 50, 75, 15), width= 5,border_radius=8)

def desenhar_motor_invertido(surface, x, y, cor_motor, cor_grades, cor_motor_borda):
    pygame.draw.rect(surface, cor_motor, (x, y, 150, 100), border_radius=10, width=0)      # motor corpo
    pygame.draw.rect(surface, cor_motor_borda, (x, y, 150, 100), border_radius=10, width=5)
    pygame.draw.rect(surface, cinza_escuro, (x - 30, y + 40, 30, 20), border_radius=0)    # motor rotor
    pygame.draw.rect(surface, cinza_escuro2, (x - 30, y + 40, 30, 20), width=5,border_radius=0)
    pygame.draw.line(surface, cor_grades, (x, y + 20), (x + 149, y + 20), width=5)         # grades1
    pygame.draw.line(surface, cor_grades, (x, y + 80), (x + 149, y + 80), width=5)         # grades2
    pygame.draw.line(surface, cor_grades, (x, y + 50), (x + 149, y + 50), width=5)         # grades3
    pygame.draw.rect(surface, cinza_escuro, (x, y + 100, 150, 40), border_radius=8)        # base motor
    pygame.draw.rect(surface, cinza_escuro2, (x, y + 100, 150, 40), width= 5,border_radius=8)

def desenhar_cana_esteira(surface, x_cana, y_cana):
    pygame.draw.rect(surface, verde, (x_cana, y_cana, 50,50), border_radius=10)

def desenhar_caldeira_ativa(surface, x, y):
    pygame.draw.rect(surface, cinza, (x, y, 400, 400), width=0)        #base
    pygame.draw.rect(surface, cinza_escuro2, (x, y, 400, 400), width=5) #borda
    pygame.draw.rect(surface, vermelho,(x + 120, y + 248, 150, 150), width=0)   #base fornalha
    pygame.draw.rect(surface, cinza_escuro2,(x + 120, y + 248, 150, 150), width=5)   #borda fornalha
    pygame.draw.rect(surface, cinza_escuro,(x - 10, y - 10, 420, 100), width=0)   #base telhado
    pygame.draw.rect(surface, cinza_escuro2,(x - 10, y - 10, 420, 100), width=5)   #borda telhado

def desenhar_caldeira_desativada(surface, x, y):
    pygame.draw.rect(surface, cinza, (x, y, 400, 400), width=0)        #base
    pygame.draw.rect(surface, cinza_escuro2, (x, y, 400, 400), width=5) #borda
    pygame.draw.rect(surface, cinza_escuro,(x + 120, y + 248, 150, 150), width=0)   #base fornalha
    pygame.draw.rect(surface, cinza_escuro2,(x + 120, y + 248, 150, 150), width=5)   #borda fornalha
    pygame.draw.rect(surface, cinza_escuro,(x - 10, y - 10, 420, 100), width=0)   #base telhado
    pygame.draw.rect(surface, cinza_escuro2,(x - 10, y - 10, 420, 100), width=5)   #borda telhado

def desenhar_caldeira_chamine(surface, x, y):
    pygame.draw.rect(surface, cinza, (x, y, 100, 500), width=0) #base chaminé
    pygame.draw.rect(surface, cinza_escuro2, (x, y, 100, 500), width=5) #borda chaminé
    pygame.draw.rect(surface, cinza_escuro, (x - 11, y, 120, 50), width=0) #base superior chaminé
    pygame.draw.rect(surface, cinza_escuro2, (x - 11, y, 120, 50), width=5) #borda base superir chaminé
    pygame.draw.rect(surface, cinza_escuro, (x - 85, y + 450, 185, 50), width=0) #base ligação
    pygame.draw.rect(surface, cinza_escuro2, (x - 85, y + 450, 185, 50), width=5) #borda ligação

def som_energia():
    som_escolhido = random.choice([eletricidade_som, eletricidade_som2])
    som_escolhido.play()

class Particle(pygame.sprite.Sprite):
    def __init__(self, x, y, groups):
        super().__init__(groups)
        
        self.image = pygame.Surface((6,6))
        self.rect = self.image.get_rect(center=(x, y))
        self.color = [random.randint(200, 255), random.randint(0, 180), random.randint(0, 60)]
        self.image.fill(self.color)
        self.vida = 50
        
        while True:
            self.dir_x = random.randint(-1,1)
            self.dir_y = random.randint(-3,-1)
            
            if self.dir_x != 0 or self.dir_y != 0:
                break
            
    def update(self):
        self.rect.x += self.dir_x
        self.rect.y += self.dir_y
        self.vida -= 1
        if self.vida <= 0:
            self.kill()

class Smoke(pygame.sprite.Sprite):
    def __init__(self, x, y, groups):
        super().__init__(groups)
        cinza = random.randint(100, 180)
        self.image = pygame.Surface((12, 12), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (cinza, cinza, cinza, 220), (6, 6), 6)
        self.rect = self.image.get_rect(center=(x, y))
        self.dir_x = random.randint(-1, 1)
        self.dir_y = random.randint(-1, -1)
        self.vida_max = 110
        self.vida = self.vida_max

    def update(self):
        self.rect.x += self.dir_x 
        self.rect.y += self.dir_y * 8
        self.vida -= 1
        self.image.set_alpha(int(120 * self.vida / self.vida_max))
        if self.vida <= 0:
            self.kill()

#looping do simulador
clock = pygame.time.Clock()
running = True
tela = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
particles = pygame.sprite.Group()

#imagem transformador
img_transformador = pygame.image.load('imagens/transformador.png').convert_alpha()
transformador_sized = pygame.transform.scale(img_transformador, (350,250))

#imagens dejuntor
img_dejuntor_on = pygame.image.load('imagens/dejuntor_eletrico_on.png').convert_alpha()
dejuntor_on_sized = pygame.transform.scale(img_dejuntor_on, (250,250))
rect_dejuntor_on = dejuntor_on_sized.get_rect(center=(800,620))

img_dejuntor_off = pygame.image.load('imagens/dejuntor_eletrico_off.png').convert_alpha()
dejuntor_off_sized = pygame.transform.scale(img_dejuntor_off, (250,250))
rect_dejuntor_off = dejuntor_off_sized.get_rect(center=(800,620))

def desenhar_transformadores(x,y):
    rect_transformador = transformador_sized.get_rect(center = (x ,y))
    tela.blit(transformador_sized, rect_transformador)

#ventilador cooler sprites
W, H, N = 64, 96, 12
sheet = pygame.image.load('imagens/ventilador_girando_sheet.png').convert_alpha()
frames = [sheet.subsurface((i * W, 0, W, H)) for i in range(N)]
parado = pygame.image.load('imagens/ventilador_parado.png').convert_alpha()

class Ventilador:
    def __init__(self):
        self.t = 0.0
        self.ligado = False

    def update(self, dt, fps_anim = 24):
        if self.ligado:
            self.t = (self.t + dt * fps_anim) % N

    def desenhar_cooler(self, tela, ponta_x, ponta_y):
        img = frames[int(self.t)] if self.ligado else parado
        tela.blit(img,(ponta_x - 22, ponta_y - H // 2))

cooler = Ventilador()

#começo do looping principal
while running:
    dt = clock.tick(60)/1000 #delta time
    if tela_atual == 'MOENDA':
        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_SPACE:
                    tela_atual = 'CALDEIRA'
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if botao_ligado_rect.collidepoint(event.pos) and energia_ligada:
                        animacao_ativa = True
                        mostrar_texto = False
                        som_on_off.play()
                        motor1.play()
                        motor2.play(-1)
                
                if event.button == 1:
                    if botao_desligado_rect.collidepoint(event.pos) and energia_ligada:
                        animacao_ativa = False
                        mostrar_texto = False
                        som_on_off.play()
                        motor2.stop()
            
                if event.button == 1:
                    if botao_shut_rect.collidepoint(event.pos) and energia_ligada:
                        animacao_ativa = False
                        mostrar_texto = not mostrar_texto
                        som_on_off.play()
                        som_shut.play(1)
                        motor2.stop()

                if event.button == 1:
                    rect_botao_potencia = pygame.Rect(x_botao_potencia, 540, 50, 25)
                    if rect_botao_potencia.collidepoint(event.pos):
                        arrastando_potencia = True

            if event.type == pygame.MOUSEBUTTONUP:
                arrastando_potencia = False

            if event.type == pygame.MOUSEMOTION:
                if arrastando_potencia:
                    x_botao_potencia = event.pos[0] - 25
                    x_botao_potencia = max(75, min(275, x_botao_potencia))
          
        if animacao_ativa and energia_ligada:
            cor_motor = vermelho
            cor_grades = vermelho_escuro
            cor_motor_borda = vermelho_escuro
            x_cana += potencia // 10
            if x_cana >= 450:
                x_cana =  0     
        else:
            cor_motor = azul
            cor_grades = azul_escuro
            cor_motor_borda = azul_escuro

        if mostrar_texto:
            cor_motor = amarelo
            cor_grades = amarelo_escuro
            cor_motor_borda = amarelo_escuro
        #cor da tela #1
        tela.fill('gray5') 

        #fios
        rect_fio_amarelo_1 = pygame.Rect(150, 200, 10, 600)
        fio_amarelo_1 = pygame.draw.rect(tela, amarelo, rect_fio_amarelo_1, width=0)
        rect_fio_amarelo_2 = pygame.Rect(150, 730, 1200, 10)
        fio_amarelo_2 = pygame.draw.rect(tela, amarelo, rect_fio_amarelo_2, width=0)

        rect_fio_azul_1 = pygame.Rect(140, 200, 10, 600)
        fio_azul_1 = pygame.draw.rect(tela, azul, rect_fio_azul_1, width=0) 
        rect_fio_azul_2 = pygame.Rect(150, 740, 1200, 10)
        fio_azul_2 = pygame.draw.rect(tela, azul, rect_fio_azul_2, width=0)       

        #texto de titulo e tags de motores e moenda
        texto_titulo = fonte.render('SIMULADOR SIMPLIFICADO DE COI - USINA - MOEGA', True, branco)

        texto_instrucoes = fonte_pequena.render('ESC PARA SAIR, SPACE PARA TROCAR DE TELA', True, cinza_escuro)
        tela.blit(texto_titulo, (20,10)) #titulo
        tela.blit(texto_instrucoes, (20,50)) #instruções

        if mostrar_texto:
            tela.blit(emergencia_text, (20,80))

        texto_motor1 = fonte_pequena.render('MOTOR #1', True, branco)
        tela.blit(texto_motor1, (30,130)) #motor 1

        texto_motor2 = fonte_pequena.render('MOTOR #2', True, branco)
        tela.blit(texto_motor2, (30,330)) #motor 2

        texto_motor3 = fonte_pequena.render('MOTOR #3', True, branco)
        tela.blit(texto_motor3, (1210,600)) #motor 3

        texto_moega = fonte_pequena.render('MOEGA', True, branco)
        tela.blit(texto_moega, (950,12)) #moega

        #motores
        desenhar_motor(tela, 25, 150, cor_motor, cor_grades, cor_motor_borda)             #1
        desenhar_motor(tela, 25, 350, cor_motor, cor_grades, cor_motor_borda)             #2
        desenhar_motor_invertido (tela, 1200,620, cor_motor, cor_grades, cor_motor_borda) #3

        #esteiras
        pygame.draw.rect(tela, cinza_escuro, (1020,50,150,700), width=0) #esteira1
        pygame.draw.rect(tela, cinza_escuro2, (1020,50,150,700), width=5)
        pygame.draw.rect(tela, cinza_escuro, (200,150,750,100), width=0) #esteira2
        pygame.draw.rect(tela, cinza_escuro2, (200,150,750,100), width=5)
        pygame.draw.rect(tela, cinza_escuro, (200,350,750,100), width=0) #esteira3
        pygame.draw.rect(tela, cinza_escuro2, (200,350,750,100), width=5)

        #esteira capas
        pygame.draw.rect(tela, verde_escuro, (200,150,50,100), width=0)  #motor1
        pygame.draw.rect(tela, (0, 80, 0), (200,150,50,100), width=5)
        pygame.draw.rect(tela, verde_escuro, (200,350,50,100), width=0)  #motor2
        pygame.draw.rect(tela, (0, 80, 0), (200,350,50,100), width=5)
        pygame.draw.rect(tela, verde_escuro, (1020,680,150,80), width=0) #motor3
        pygame.draw.rect(tela, (0, 80, 0), (1020,680,150,80), width=5)

        #moenda
        pygame.draw.rect(tela, cinza_escuro, (750,50,500,500), width=0)  #moenda_externa
        pygame.draw.rect(tela, cinza_escuro2, (750,50,500,500), width=5)
        pygame.draw.rect(tela, verde_escuro, (775,70,450,450), width=0)  #moenda_interna 
        pygame.draw.rect(tela, cinza_escuro2, (775,70,450,450), width=5) 

        #canas esteira
        pygame.draw.rect(tela, verde, (x_cana+250, y_cana+175, 50,50), border_radius=10) #1
        pygame.draw.rect(tela, verde, (x_cana+250, y_cana+375, 50,50), border_radius=10) #2
        
        #controle
        pygame.draw.rect(tela, cinza, (20,500,360,200), width=0)
        pygame.draw.rect(tela, (10,10,10), (20,500,360,200), width=5)
        
        #botões on, off, emergencia e potencia
        rect_botao_on = pygame.Rect(39,590,70,70)
        pygame.draw.ellipse(tela, verde, rect_botao_on, width=0)
        pygame.draw.ellipse(tela, verde_escuro, rect_botao_on, width=5)
        btn_on_txt = fonte_pequena.render('ON', True, branco)
        rect_btn_on_txt = btn_on_txt.get_rect(center=rect_botao_on.center)
        tela.blit(btn_on_txt, rect_btn_on_txt)
        #botão off
        rect_botao_off = pygame.Rect(289,590,70,70)
        pygame.draw.ellipse(tela, vermelho, rect_botao_off, width=0)
        pygame.draw.ellipse(tela, vermelho_escuro, rect_botao_off, width=5)
        btn_off_txt = fonte_pequena.render('OFF', True, branco)
        rect_btn_off_txt = btn_off_txt.get_rect(center=rect_botao_off.center)
        tela.blit(btn_off_txt, rect_btn_off_txt)
        #emergencia
        rect_botao_shut = pygame.Rect(165,590,70,70)
        pygame.draw.ellipse(tela, amarelo, rect_botao_shut,width=0)
        pygame.draw.ellipse(tela, amarelo_escuro, rect_botao_shut, width=5)
        btn_shut_txt = fonte_pequena.render('SHUT', True, branco)
        rect_btn_shut_txt = btn_shut_txt.get_rect(center=rect_botao_shut.center)
        tela.blit(btn_shut_txt, rect_btn_shut_txt)
        #potencia barra
        potencia = (x_botao_potencia - 75) * 100 // 200
        pygame.draw.rect(tela, cinza_escuro, (75,540,250,25), width=0)
        pygame.draw.rect(tela, cinza_escuro2, (75,540,250,25), width=5) 
        btn_potencia_txt = fonte_pequena.render('POTÊNCIA', True, branco)
        tela.blit(btn_potencia_txt, (140, 512))
        #potencia parte movel
        pygame.draw.rect(tela, cinza_escuro2, (x_botao_potencia, 540, 50, 25))

        #texto produção e dados
        if energia_ligada and animacao_ativa and caldeira_ativa and pressao_caldeira > 30:
            producao_inicial += (potencia * dt) / 12

        texto_producao = fonte.render(f'A PRODUÇÃO ATUAL É {producao_inicial:.1f} KG/h', True, branco)
        tela.blit(texto_producao, (785, 75))

        if energia_ligada and caldeira_ativa:
            aumento_pressao = 8 * dt
            pressao_caldeira = min(40, pressao_caldeira + aumento_pressao)

        if energia_ligada and not caldeira_ativa:
            taxa_queda = 1 
            pressao_caldeira = max(0, pressao_caldeira - taxa_queda * dt)

        texto_pressao = fonte_pequena.render(f'A PRESSÃO ATUAL É {pressao_caldeira:.1f} BAR', True, branco)
        tela.blit(texto_pressao, (785, 140))

        if energia_ligada:
            texto_energia_ligada = fonte_pequena.render('O QUADRO DE ENERGIA ESTÁ LIGADO', True, verde)
            tela.blit(texto_energia_ligada, (785, 110))
        else:
            texto_energia_desligada = fonte_pequena.render('O QUADRO DE ENERGIA ESTÁ DESLIGADO', True, vermelho)
            tela.blit(texto_energia_desligada, (785, 110))

    else:
        
        boca_caldeira = (20, 350)
        topo_chamine = (500, 250)

        if caldeira_ativa:
            contador += 1
            if contador % 2 == 0:
                Particle(215, 700, particles)
                Particle(230, 720, particles)
                Particle(200, 720, particles)
            if contador % 4 == 0:
                Smoke(550, 250, particles)
                Smoke(570, 250, particles)
                Smoke(530, 250, particles)

        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_SPACE:
                    tela_atual = 'MOENDA'

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if botao_ligado_2_rect.collidepoint(event.pos) and energia_ligada == True:
                        caldeira_som.play(-1)
                        mostrar_texto = False
                        caldeira_ativa = True

                    if botao_desligado_2_rect.collidepoint(event.pos) and energia_ligada == True:
                        mostrar_texto = False
                        caldeira_ativa = False

                    if botao_shut_2_rect.collidepoint(event.pos) and energia_ligada == True:
                        animacao_ativa = False
                        caldeira_ativa = False
                        mostrar_texto = True

                    if rect_dejuntor_on.collidepoint(event.pos):
                        som_energia()
                        motor1.stop()
                        motor2.stop()
                        energia_ligada = not energia_ligada
                        animacao_ativa = False

        tela.fill('gray5') #cor tela fundo

        #fios e ligações
        rect_fio_amarelo_1 = pygame.Rect(968, 200, 10, 365)
        fio_amarelo_1 = pygame.draw.rect(tela, amarelo, rect_fio_amarelo_1, width=0)

        rect_fio_amarelo_2 = pygame.Rect(328, 200, 650, 10)
        fio_amarelo_2 = pygame.draw.rect(tela, amarelo, rect_fio_amarelo_2, width=0)

        rect_fio_amarelo_3 = pygame.Rect(328, 562, 650, 7)
        fio_amarelo_3 = pygame.draw.rect(tela, amarelo, rect_fio_amarelo_3, width=0)

        rect_fio_amarelo_4 = pygame.Rect(867, 200, 10, 365)
        fio_amarelo_4 = pygame.draw.rect(tela, amarelo, rect_fio_amarelo_4, width=0)

        rect_fio_verde_1 = pygame.Rect(1240, 80, 10, 660)
        fio_verde_1 = pygame.draw.rect(tela, verde, rect_fio_verde_1, width=0)

        rect_fio_verde_2 = pygame.Rect(220, 120, 880, 10)
        fio_verde_2 = pygame.draw.rect(tela, verde, rect_fio_verde_2, width=0)

        rect_fio_verde_3 = pygame.Rect(500, 700, 680, 10)
        fio_verde_3 = pygame.draw.rect(tela, verde, rect_fio_verde_3, width=0)

        rect_fio_azul_1 = pygame.Rect(1160, 80, 10, 660)
        fio_azul_1 = pygame.draw.rect(tela, azul, rect_fio_azul_1, width=0)

        rect_fio_azul_2 = pygame.Rect(220, 160, 880, 10)
        fio_azul_2 = pygame.draw.rect(tela, azul, rect_fio_azul_2, width=0)

        rect_fio_azul_3 = pygame.Rect(500, 660, 680, 10)
        fio_azul_3 = pygame.draw.rect(tela, azul, rect_fio_azul_3, width=0)

        if energia_ligada:
            tela.blit(dejuntor_on_sized, rect_dejuntor_on)
        else:
            tela.blit(dejuntor_off_sized, rect_dejuntor_off)
        if mostrar_texto:
            tela.blit(emergencia_text, (20,70))

        #textos
        titulo_segunda_tela = fonte.render('CALDEIRA E QUADRO DE ENERGIA', True, branco) #texto titulo
        tela.blit(titulo_segunda_tela, (20,10))

        texto_instrucoes_segunda_tela = fonte_pequena.render('ESC PARA SAIR, SPACE PARA TROCAR DE TELA', True, cinza_escuro)
        tela.blit(texto_instrucoes_segunda_tela, (20,50)) #instruções

        texto_controle_dejuntor = fonte_pequena.render('PAINEL ELETRICO', True, branco)
        tela.blit(texto_controle_dejuntor, (680, 475))

        #caldeira - desenhos
        if caldeira_ativa == False or energia_ligada == False:
            caldeira_som.stop()
            desenhar_caldeira_desativada(tela, 20, 350)
            texto_caldeira = fonte_pequena.render(f'CALDEIRA E CHAMINÉ [DESLIGADA]', True, branco)
            tela.blit(texto_caldeira, (40,310))
        else:
            desenhar_caldeira_ativa(tela, 20, 350)
            texto_caldeira = fonte_pequena.render(f'CALDEIRA E CHAMINÉ [LIGADA]', True, branco)
            tela.blit(texto_caldeira, (40,310))
            particles.draw(tela)

        #caldeira - chaminé
        desenhar_caldeira_chamine(tela, 500, 250)

        #motor cooler
        cooler.ligado = energia_ligada and animacao_ativa
        cooler.update(dt)

        desenhar_motor_cooler(tela, 940, 260, cor_motor, cor_grades, cor_motor_borda)
        cooler.desenhar_cooler(tela, 1045, 285)

        desenhar_motor_cooler(tela, 940, 525, cor_motor, cor_grades, cor_motor_borda)
        cooler.desenhar_cooler(tela, 1045, 550)

        #transformadores
        desenhar_transformadores(1200,650)
        texto_transformador1 = fonte_pequena.render('T#1', True, branco)
        tela.blit(texto_transformador1, (1245, 618))

        desenhar_transformadores(1200,385)
        texto_transformador2 = fonte_pequena.render('T#2', True, branco)
        tela.blit(texto_transformador2, (1245, 353))

        desenhar_transformadores(1200,120)
        texto_transformador3 = fonte_pequena.render('T#3', True, branco)
        tela.blit(texto_transformador3, (1245, 88))

        #atualizando particulas
        particles.update()
        
        #controle - painel interno - painel externo 
        pygame.draw.rect(tela, cinza_escuro, (50,100,290,200), width=0)
        pygame.draw.rect(tela, (10,10,10), (50,100,290,200), width=5) 

        #botões on, off, emergencia e potencia

        #on
        pygame.draw.ellipse(tela, verde, botao_ligado_2_rect, width=0)
        pygame.draw.ellipse(tela, verde_escuro, botao_ligado_2_rect, width=5)
        btn_on_txt = fonte.render('ON', True, branco)          
        btn_on_txt_rect = btn_on_txt.get_rect(center=botao_ligado_2_rect.center)
        tela.blit(btn_on_txt, btn_on_txt_rect)
        #off
        pygame.draw.ellipse(tela, vermelho, botao_desligado_2_rect, width=0)    
        pygame.draw.ellipse(tela, vermelho_escuro, botao_desligado_2_rect, width=5)
        btn_off_txt = fonte.render('OFF', True, branco)         
        btn_off_txt_rect = btn_off_txt.get_rect(center= botao_desligado_2_rect.center)
        tela.blit(btn_off_txt, btn_off_txt_rect)
        # emergência
        pygame.draw.ellipse(tela, amarelo, botao_shut_2_rect, width=0)
        pygame.draw.ellipse(tela, amarelo_escuro, botao_shut_2_rect, width=5)
        btn_shut_txt = fonte_pequena.render('SHUT', True, branco)
        btn_shut_txt_rect = btn_shut_txt.get_rect(center=botao_shut_2_rect.center)
        tela.blit(btn_shut_txt, btn_shut_txt_rect)
    
    #mais configs essenciais do codigo -- finals
    pygame.display.flip()
pygame.quit()