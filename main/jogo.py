import pygame   # biblioteca principal do jogo: gráficos, eventos, som
import os        # para montar caminhos de arquivos de forma multiplataforma
import sys       # para encerramento do programa (não usado diretamente aqui, mas mantido por compatibilidade)
import math      # para cálculos matemáticos como seno/cosseno usados nos efeitos visuais

# =========================
# CONFIGURAÇÕES GERAIS
# =========================
WIDTH, HEIGHT = 1280, 720   # resolução da janela do jogo em pixels
GROUND_Y      = 600         # coordenada Y do chão — personagens ficam posicionados acima disso

# BASE_DIR sobe dois níveis a partir deste arquivo para encontrar a raiz do projeto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS   = os.path.join(BASE_DIR, "assets")   # pasta raiz de todos os recursos gráficos e sonoros

FRAME_W = 128   # largura original dos frames de sprite (referência, não usada no escalonamento)
FRAME_H = 146   # altura original dos frames de sprite (referência, não usada no escalonamento)

# =========================
# ANIMAÇÕES
# =========================

# Funções auxiliares que montam listas de caminhos relativos para cada pasta de animação
# Cada função recebe a subpasta e os nomes dos arquivos, e retorna a lista de caminhos

def _z(folder, *names):
    """Monta caminhos para animações do Zeus dentro de zeus_animations/<folder>/"""
    return [os.path.join("zeus_animations", folder, n) for n in names]

def _ei(folder, *names):
    """Monta caminhos para animações do Einstein dentro de einstein_animations/<folder>/"""
    return [os.path.join("einstein_animations", folder, n) for n in names]

def _h(folder, *names):
    """Monta caminhos para animações do Hades dentro de hades_animations/<folder>/"""
    return [os.path.join("hades_animations", folder, n) for n in names]

def _t(folder, *names):
    """Monta caminhos para animações do Tesla dentro de tesla_animations/<folder>/"""
    return [os.path.join("tesla_animations", folder, n) for n in names]

def _leo(folder, *names):
    """Monta caminhos para animações do Tesla dentro de tesla_animations/<folder>/"""
    return [os.path.join("professor_leonardo_pixel_art", folder, n) for n in names]

# Dicionário com todas as animações de todos os personagens
# Cada personagem tem suas animações mapeadas por nome (idle, walk, run, punch, etc.)
SEPARATE_ANIMATIONS = {
    # --------------------------------------------------
    # ZEUS
    # --------------------------------------------------
    "zeus": {
        "idle":    _z("idle",
                      "idle_frame_01.png", "idle_frame_02.png",
                      "idle_frame_03.png", "idle_frame_04.png"),

        "walk":    _z("walk",
                      "walk_frame_01.png", "walk_frame_02.png",
                      "walk_frame_03.png", "walk_frame_04.png",
                      "walk_frame_05.png", "walk_frame_06.png"),

        "run":     _z("run",
                      "run_frame_01.png", "run_frame_02.png",
                      "run_frame_03.png", "run_frame_04.png",
                      "run_frame_05.png", "run_frame_06.png"),

        "punch":   _z("punch",
                      "punch_frame_01.png", "punch_frame_02.png",
                      "punch_frame_03.png"),

        "kick":    _z("kick",
                      "kick_frame_01.png", "kick_frame_02.png",
                      "kick_frame_03.png"),

        "jump":    _z("jump",
                      "jump_frame_01.png", "jump_frame_02.png",
                      "jump_frame_03.png", "jump_frame_04.png"),

        "special": _z("special",
                      "special_frame_01.png", "special_frame_02.png",
                      "special_frame_03.png", "special_frame_04.png",
                      "special_frame_05.png", "special_frame_06.png"),

        "crouch":  _z("jump",  "jump_frame_01.png"),
        "hit":     _z("idle",  "idle_frame_02.png"),
        "block":   _z("block", "block_frame_02.png"),
        "victory": _z("idle",  "idle_frame_04.png"),
    },

    # --------------------------------------------------
    # EINSTEIN
    # --------------------------------------------------
    "einstein": {
        "idle":    _ei("idle",
                       "idle_frame_01.png", "idle_frame_02.png",
                       "idle_frame_03.png", "idle_frame_04.png"),

        "walk":    _ei("walk",
                       "walk_frame_01.png", "walk_frame_02.png",
                       "walk_frame_03.png", "walk_frame_04.png",
                       "walk_frame_05.png", "walk_frame_06.png"),

        "run":     _ei("run",
                       "run_frame_01.png", "run_frame_02.png",
                       "run_frame_03.png", "run_frame_04.png",
                       "run_frame_05.png", "run_frame_06.png"),

        "punch":   _ei("punch",
                       "punch_frame_01.png", "punch_frame_02.png",
                       "punch_frame_03.png"),

        "kick":    _ei("kick",
                       "kick_frame_01.png", "kick_frame_02.png",
                       "kick_frame_03.png"),

        "jump":    _ei("jump",
                       "jump_frame_01.png", "jump_frame_02.png",
                       "jump_frame_03.png", "jump_frame_04.png"),

        "special": _ei("special",
                       "special_frame_01.png", "special_frame_02.png",
                       "special_frame_03.png", "special_frame_04.png",
                       "special_frame_05.png", "special_frame_06.png") +
                   _ei("super",
                       "super_frame_01.png", "super_frame_02.png",
                       "super_frame_03.png", "super_frame_04.png",
                       "super_frame_05.png", "super_frame_06.png",
                       "super_frame_07.png", "super_frame_08.png"),

        "crouch":  _ei("jump",  "jump_frame_01.png"),
        "hit":     _ei("idle",  "idle_frame_02.png"),
        "block":   _ei("block", "block_frame_01.png"),
        "victory": _ei("idle",  "idle_frame_04.png"),
    },

    # --------------------------------------------------
    # HADES
    # --------------------------------------------------
    "hades": {
        "idle":    _h("idle",
                      "idle_frame_01.png", "idle_frame_02.png",
                      "idle_frame_03.png", "idle_frame_04.png"),

        "walk":    _h("walk",
                      "walk_frame_01.png", "walk_frame_02.png",
                      "walk_frame_03.png", "walk_frame_04.png",
                      "walk_frame_05.png", "walk_frame_06.png"),

        "run":     _h("run",
                      "run_frame_01.png", "run_frame_02.png",
                      "run_frame_03.png", "run_frame_04.png",
                      "run_frame_05.png", "run_frame_06.png"),

        "punch":   _h("punch",
                      "punch_frame_01.png", "punch_frame_02.png",
                      "punch_frame_03.png"),

        "kick":    _h("kick",
                      "kick_frame_01.png", "kick_frame_02.png",
                      "kick_frame_03.png"),

        "jump":    _h("jump",
                      "jump_frame_01.png", "jump_frame_02.png",
                      "jump_frame_03.png", "jump_frame_04.png"),

        "special": _h("special",
                      "special_frame_01.png", "special_frame_02.png",
                      "special_frame_03.png", "special_frame_04.png",
                      "special_frame_05.png", "special_frame_06.png") +
                   _h("super",
                      "super_frame_01.png", "super_frame_02.png",
                      "super_frame_03.png", "super_frame_04.png",
                      "super_frame_05.png", "super_frame_06.png",
                      "super_frame_07.png", "super_frame_08.png"),

        "crouch":  _h("jump",  "jump_frame_01.png"),
        "hit":     _h("idle",  "idle_frame_02.png"),
        "block":   _h("block", "block_frame_02.png"),
        "victory": _h("idle",  "idle_frame_04.png"),
    },

    # --------------------------------------------------
    # TESLA
    # --------------------------------------------------
    "tesla": {
        "idle":    _t("idle",
                      "tesla_idle_1.png", "tesla_idle_2.png",
                      "tesla_idle_3.png", "tesla_idle_4.png"),

        "walk":    _t("walk",
                      "tesla_walk_1.png", "tesla_walk_2.png",
                      "tesla_walk_3.png", "tesla_walk_4.png",
                      "tesla_walk_5.png", "tesla_walk_6.png"),

        "run":     _t("run",
                      "tesla_run_1.png", "tesla_run_2.png",
                      "tesla_run_3.png", "tesla_run_4.png",
                      "tesla_run_5.png", "tesla_run_6.png"),

        "punch":   _t("punch",
                      "tesla_punch_1.png", "tesla_punch_2.png",
                      "tesla_punch_3.png"),

        "kick":    _t("kick",
                      "tesla_kick_1.png", "tesla_kick_2.png",
                      "tesla_kick_3.png"),

        "jump":    _t("jump",
                      "tesla_jump_1.png", "tesla_jump_2.png",
                      "tesla_jump_3.png", "tesla_jump_4.png"),

        "special": _t("special",
                      "tesla_special_1.png", "tesla_special_2.png",
                      "tesla_special_3.png", "tesla_special_4.png",
                      "tesla_special_5.png", "tesla_special_6.png") +
                   _t("super",
                      "tesla_super_1.png", "tesla_super_2.png",
                      "tesla_super_3.png", "tesla_super_4.png",
                      "tesla_super_5.png", "tesla_super_6.png",
                      "tesla_super_7.png", "tesla_super_8.png"),

        "crouch":  _t("jump",  "tesla_jump_1.png"),
        "hit":     _t("idle",  "tesla_idle_2.png"),
        "block":   _t("block", "tesla_block_2.png"),
        "victory": _t("idle",  "tesla_idle_4.png"),
    },

    # --------------------------------------------------
    # PROFESSOR LEONARDO
    # --------------------------------------------------
    "leo": {
        "idle":    _leo("idle",
                        "leonardo_idle_1.png", "leonardo_idle_2.png",
                        "leonardo_idle_3.png", "leonardo_idle_4.png"),

        "walk":    _leo("walk",
                        "leonardo_walk_1.png", "leonardo_walk_2.png",
                        "leonardo_walk_3.png", "leonardo_walk_4.png",
                        "leonardo_walk_5.png", "leonardo_walk_6.png"),

        "run":     _leo("run",
                        "leonardo_run_1.png", "leonardo_run_2.png",
                        "leonardo_run_3.png", "leonardo_run_4.png",
                        "leonardo_run_5.png", "leonardo_run_6.png"),

        "punch":   _leo("punch",
                        "leonardo_punch_1.png", "leonardo_punch_2.png",
                        "leonardo_punch_3.png"),

        "kick":    _leo("kick",
                        "leonardo_kick_1.png", "leonardo_kick_2.png",
                        "leonardo_kick_3.png"),

        "jump":    _leo("jump",
                        "leonardo_jump_1.png", "leonardo_jump_2.png",
                        "leonardo_jump_3.png", "leonardo_jump_4.png"),

        "special": _leo("special",
                        "leonardo_special_1.png", "leonardo_special_2.png",
                        "leonardo_special_3.png", "leonardo_special_4.png",
                        "leonardo_special_5.png", "leonardo_special_6.png") +
                   _leo("super",
                        "leonardo_super_1.png", "leonardo_super_2.png",
                        "leonardo_super_3.png", "leonardo_super_4.png",
                        "leonardo_super_5.png", "leonardo_super_6.png",
                        "leonardo_super_7.png", "leonardo_super_8.png"),

        "crouch":  _leo("jump",    "leonardo_jump_1.png"),
        "hit":     _leo("idle",    "leonardo_idle_2.png"),
        "block":   _leo("defense", "leonardo_defense_1.png"),
        "victory": _leo("idle",    "leonardo_idle_4.png"),
    },
}

# Mapeamento do nome do arquivo do personagem para a chave usada no dicionário de animações
CHAR_KEY_MAP = {
    "einstein.png":                    "einstein",
    "zeus.png":                        "zeus",
    "hades.png":                       "hades",
    "tesla.png":                       "tesla",
    "leo.png":                         "leo",
    "leonardo.png":                    "leo",
    "professor_leonardo.png":          "leo",
    "professor_leonardo_pixel_art.png":"leo",
}

# =========================
# UTILITÁRIOS
# =========================

def safe_load_image(path):
    """
    Carrega uma imagem com segurança.
    Se o arquivo não existir, gera um quadrado magenta (rosa choque) como placeholder,
    para que o jogo não quebre por falta de asset.
    """
    if not os.path.exists(path):                          # verifica se o arquivo existe no disco
        print(f"AVISO: não encontrado → {path}")          # avisa no console qual arquivo está faltando
        surf = pygame.Surface((128, 200), pygame.SRCALPHA) # cria superfície transparente como substituto
        surf.fill((255, 0, 255, 180))                     # preenche com magenta semi-transparente (fácil de identificar)
        return surf                                       # retorna o placeholder
    return pygame.image.load(path).convert_alpha()        # carrega e converte a imagem com canal alpha (transparência)


def find_asset(relative_path):
    """
    Procura um arquivo em vários locais possíveis do projeto.
    Isso garante compatibilidade independente de onde o script é executado.
    Retorna o primeiro caminho que existir, ou um caminho padrão caso nenhum seja encontrado.
    """
    candidates = [
        os.path.join(ASSETS,   relative_path),                                              # pasta assets da raiz
        os.path.join(BASE_DIR, relative_path),                                              # raiz do projeto
        os.path.join(os.path.dirname(os.path.abspath(__file__)), relative_path),            # mesma pasta do script
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", relative_path),  # assets ao lado do script
    ]
    for p in candidates:              # percorre todos os candidatos
        if os.path.exists(p):         # verifica qual existe
            return p                  # retorna o primeiro encontrado
    return os.path.join(ASSETS, relative_path)  # fallback para o caminho padrão mesmo que não exista


# =========================
# ESPECIAL DO ZEUS — RAIO EM ÁREA
# Dispara um raio horizontal que varre toda a frente do Zeus.
# Usa sprites da pasta zeus_animations/special/ ou gera visual procedural.
# Dano alto (70), atinge qualquer inimigo na frente independente da distância.
# =========================
class ZeusLightningBeam:
    """
    Especial do Zeus: Raio Divino.
    Um feixe de energia elétrica que cobre toda a extensão à frente do Zeus.
    Animado quadro a quadro com sprites ou com efeito visual procedural amarelo/branco.
    """
    DAMAGE   = 70    # dano total causado ao inimigo se acertar
    DURATION = 40    # duração total do efeito em frames (≈ 0,67 s a 60 fps)

    def __init__(self, x, y, direction, owner_char):
        self.active    = True                # indica que o efeito está ativo
        self.direction = direction           # direção do dono (+1 = direita, -1 = esquerda)
        self.timer     = self.DURATION       # contador regressivo de frames
        self.hit_done  = False               # garante que o dano seja aplicado apenas uma vez
        self._angle    = 0                   # ângulo para animação visual (oscilação)

        # Define a posição e tamanho do raio conforme a direção do personagem
        beam_w = WIDTH   # o raio vai até a borda da tela (toda a frente)
        beam_h = 40      # espessura do feixe em pixels

        # Posiciona o raio a partir do personagem até a borda da tela na direção correta
        if direction == 1:                                      # olhando para a direita
            self.rect = pygame.Rect(x, y - beam_h // 2, beam_w, beam_h)
        else:                                                   # olhando para a esquerda
            self.rect = pygame.Rect(0, y - beam_h // 2, x, beam_h)

        # Tenta carregar sprites específicos do Zeus para o raio
        self.frames  = []         # lista de frames de animação do raio
        self.f_index = 0          # índice do frame atual
        self.f_timer = 0          # timer para controlar velocidade da animação

        for i in range(1, 7):    # tenta carregar até 6 frames do sprite do raio
            path = find_asset(os.path.join("zeus_animations", "special",
                                           f"special_frame_0{i}.png"))
            if os.path.exists(path):
                raw  = pygame.image.load(path).convert_alpha()          # carrega o sprite
                img  = pygame.transform.scale(raw, (self.rect.w, beam_h))  # escala para cobrir o raio
                self.frames.append(img)                                 # adiciona à lista

    def update(self, enemy):
        """
        Atualiza o estado do raio a cada frame.
        Aplica dano apenas uma vez (no início), depois conta o tempo até sumir.
        """
        self.timer -= 1          # decrementa o contador de duração
        self._angle += 15        # avança o ângulo para efeitos de oscilação visual

        # Avança o frame da animação de sprite se houver
        if self.frames:
            self.f_timer += 1
            if self.f_timer >= 4:      # troca de frame a cada 4 frames do jogo
                self.f_timer  = 0
                self.f_index  = (self.f_index + 1) % len(self.frames)  # cicla pelos frames

        # Aplica o dano uma única vez (no primeiro frame ativo)
        if not self.hit_done:
            if self.rect.colliderect(enemy.rect) and not enemy.blocking:  # verifica colisão com inimigo
                enemy.health     = max(0, enemy.health - self.DAMAGE)    # reduz vida do inimigo
                enemy.hit_effect = 30                                     # ativa efeito de piscar vermelho
            self.hit_done = True   # marca que o dano já foi aplicado

        if self.timer <= 0:        # quando o tempo acabar, desativa o efeito
            self.active = False

    def draw(self, screen):
        """
        Desenha o raio na tela.
        Usa sprites se disponíveis; caso contrário, desenha o raio de forma procedural.
        """
        if not self.active:        # não desenha se estiver inativo
            return

        # Calcula a opacidade com base no tempo restante (começa forte, vai sumindo)
        alpha = min(255, int(255 * (self.timer / self.DURATION)))

        if self.frames:
            # Usa sprites: aplica o frame atual com transparência
            img = self.frames[self.f_index].copy()   # copia para não modificar o original
            img.set_alpha(alpha)                      # aplica transparência
            screen.blit(img, self.rect.topleft)       # desenha na posição do raio
        else:
            # Desenha o raio proceduralmente com formas geométricas
            surf = pygame.Surface((self.rect.w, self.rect.h), pygame.SRCALPHA)  # superfície transparente

            # Camada base: brilho amarelo suave
            base_col = (255, 230, 50, int(alpha * 0.4))
            pygame.draw.rect(surf, base_col, (0, 0, self.rect.w, self.rect.h))

            # Núcleo do raio: linha branca/amarela brilhante no centro
            core_col = (255, 255, 200, alpha)
            pygame.draw.rect(surf, core_col,
                             (0, self.rect.h // 2 - 6, self.rect.w, 12))

            # Zigzag elétrico desenhado sobre o feixe para dar aparência de raio
            pts    = []                         # lista de pontos do zigzag
            step   = 30                         # distância horizontal entre os pontos
            offset = int(math.sin(math.radians(self._angle)) * 8)  # oscilação vertical
            for px in range(0, self.rect.w, step):
                py = self.rect.h // 2 + (offset if (px // step) % 2 == 0 else -offset)
                pts.append((px, py))            # adiciona ponto alternando cima/baixo

            if len(pts) >= 2:
                pygame.draw.lines(surf, (255, 255, 255, alpha), False, pts, 3)  # desenha o zigzag

            screen.blit(surf, self.rect.topleft)   # renderiza na tela


# =========================
# ESPECIAL DO EINSTEIN — ONDA DE CHOQUE (AREA PUSH)
# Uma explosão de energia gravitacional que empurra e causa dano em área.
# Efeito visual de onda expansiva com círculos concêntricos azuis.
# Dano médio (55), atinge inimigo se estiver dentro do raio de alcance.
# =========================
class EinsteinShockwave:
    """
    Especial do Einstein: Onda de Choque Relativística.
    Uma onda de energia que se expande a partir do Einstein, causando dano em área.
    Visualmente representada por círculos concêntricos que crescem e somem.
    """
    DAMAGE    = 55    # dano causado ao inimigo se atingido pela onda
    MAX_RANGE = 500   # raio máximo da onda em pixels antes de dissipar
    SPEED     = 18    # velocidade de expansão da onda em pixels por frame

    def __init__(self, x, y, direction, owner_char):
        self.active    = True           # efeito ativo
        self.direction = direction      # direção do personagem
        self.cx        = x              # centro X da onda (posição do Einstein)
        self.cy        = y              # centro Y da onda (posição do Einstein)
        self.radius    = 30             # raio atual (começa pequeno e cresce)
        self.hit_done  = False          # flag para aplicar dano apenas uma vez

        # Retângulo de área usado para detecção de colisão (se atualiza com o raio)
        if direction == 1:              # onda vai para a direita
            self.rect = pygame.Rect(x, y - 100, 0, 200)
        else:                           # onda vai para a esquerda
            self.rect = pygame.Rect(x, y - 100, 0, 200)

    def update(self, enemy):
        """
        Expande o raio da onda a cada frame.
        Aplica dano quando o inimigo é alcançado pela expansão.
        """
        self.radius += self.SPEED    # expande a onda

        # Atualiza o retângulo de colisão para acompanhar a expansão em direção ao inimigo
        if self.direction == 1:      # expansão para a direita
            self.rect = pygame.Rect(self.cx, self.cy - 100,
                                    self.radius, 200)
        else:                        # expansão para a esquerda
            self.rect = pygame.Rect(self.cx - self.radius, self.cy - 100,
                                    self.radius, 200)

        # Aplica dano quando a onda toca o inimigo pela primeira vez
        if not self.hit_done and self.rect.colliderect(enemy.rect):
            if not enemy.blocking:
                enemy.health     = max(0, enemy.health - self.DAMAGE)  # reduz vida
                enemy.hit_effect = 25                                   # efeito visual de dano
            self.hit_done = True   # dano aplicado, não repete

        if self.radius >= self.MAX_RANGE:   # onda atingiu o alcance máximo: desativa
            self.active = False

    def draw(self, screen):
        """
        Desenha a onda com círculos concêntricos semi-transparentes.
        O efeito fica mais transparente conforme a onda se expande.
        """
        if not self.active:
            return

        # Opacidade diminui conforme a onda cresce (mais forte no centro, some ao longe)
        progress = self.radius / self.MAX_RANGE          # 0.0 (início) → 1.0 (fim)
        alpha    = max(0, int(255 * (1 - progress)))     # 255 no início, 0 no fim

        # Desenha vários anéis concêntricos com raios decrescentes
        for i in range(4):                              # 4 anéis sobrepostos
            r = max(1, self.radius - i * 20)            # cada anel é um pouco menor
            a = max(0, alpha - i * 40)                  # cada anel é um pouco mais transparente

            surf = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)  # superfície do anel

            # Cor azul-branco para Einstein (ciência/energia)
            col_outer = (80, 180, 255, a)         # azul claro semi-transparente
            col_inner = (200, 240, 255, a // 2)   # branco-azulado mais transparente

            pygame.draw.circle(surf, col_outer, (r, r), r, 3)          # borda do anel
            pygame.draw.circle(surf, col_inner, (r, r), max(1, r - 8)) # interior do anel

            # Posiciona o anel centrado na origem da onda
            screen.blit(surf, (self.cx - r, self.cy - r))


# =========================
# ESPECIAL DO HADES — DISPARO DE ALMAS
# Lança múltiplas almas-projétil que percorrem a tela na diagonal.
# Cada alma causa dano individual. Visualmente roxo/lilás com trilha etérea.
# Total de 3 almas, cada uma causando 25 de dano = 75 no máximo se todas acertarem.
# =========================
class HadesSoulProjectile:
    """
    Especial do Hades: Disparo de Almas.
    Uma alma individual disparada em uma trajetória levemente ondulada.
    Visualmente roxo/espectral, com trilha que simula uma forma etérea flutuando.
    """
    SPEED  = 14   # velocidade horizontal da alma em pixels por frame
    DAMAGE = 25   # dano causado por cada alma que acerta

    def __init__(self, x, y, direction, offset_y=0):
        self.active    = True        # alma ativa
        self.direction = direction   # direção de disparo
        self.rect      = pygame.Rect(x, y + offset_y, 50, 50)  # hitbox da alma
        self.wave_t    = offset_y    # fase de oscilação vertical (diferente por alma)
        self._angle    = 0           # ângulo de rotação visual

        # Tenta carregar o sprite de projétil do Hades
        sprite_path = find_asset(os.path.join("hades_animations", "special", "projectile.png"))
        if os.path.exists(sprite_path):
            raw        = pygame.image.load(sprite_path).convert_alpha()  # carrega sprite
            self.image = pygame.transform.scale(raw, (50, 50))           # escala para o tamanho da alma
        else:
            # Gera sprite procedural: círculo roxo/espectral
            self.image = pygame.Surface((50, 50), pygame.SRCALPHA)       # superfície transparente
            pygame.draw.circle(self.image, (180, 0, 255), (25, 25), 25)  # corpo roxo
            pygame.draw.circle(self.image, (220, 150, 255, 160),
                               (25, 25), 14)                              # brilho interno lilás
            pygame.draw.circle(self.image, (255, 255, 255, 80),
                               (18, 18), 6)                               # reflexo branco

        if direction == -1:                                               # espelha para a esquerda
            self.image = pygame.transform.flip(self.image, True, False)

    def update(self, enemy):
        """
        Move a alma e detecta colisão com o inimigo.
        O movimento é horizontal com leve ondulação vertical (efeito etéreo).
        """
        self.rect.x += self.SPEED * self.direction   # move horizontalmente
        self.wave_t  += 0.15                          # avança fase da oscilação
        self.rect.y  += int(math.sin(self.wave_t) * 3)  # oscilação vertical suave
        self._angle   = (self._angle + 8) % 360      # rotação visual contínua

        # Verifica saída de tela
        if self.rect.right < 0 or self.rect.left > WIDTH:
            self.active = False
            return

        # Detecta colisão com o inimigo
        if self.active and self.rect.colliderect(enemy.rect):
            if not enemy.blocking:
                enemy.health     = max(0, enemy.health - self.DAMAGE)  # aplica dano
                enemy.hit_effect = 20                                   # efeito de hit
            self.active = False    # alma some ao colidir

    def is_done(self):
        """Retorna True se a alma já cumpriu seu ciclo e pode ser removida."""
        return not self.active

    def draw(self, screen):
        """Desenha a alma com rotação e leve pulsação."""
        if not self.active:
            return
        rotated = pygame.transform.rotate(self.image, self._angle)    # rotaciona o sprite
        pos     = rotated.get_rect(center=self.rect.center)           # centraliza o sprite rotacionado
        screen.blit(rotated, pos)                                     # desenha na tela


class HadesSoulBarrage:
    """
    Gerenciador do especial do Hades.
    Controla um grupo de 3 almas disparadas em sequência com pequeno intervalo.
    Fica ativo enquanto pelo menos uma alma ainda estiver voando.
    """
    NUM_SOULS    = 3    # quantidade de almas disparadas
    SPAWN_DELAY  = 10   # intervalo em frames entre cada alma disparada

    def __init__(self, x, y, direction, owner_char):
        self.active    = True        # gerenciador ativo
        self.direction = direction   # direção comum a todas as almas
        self.x         = x          # posição X de origem
        self.y         = y          # posição Y de origem
        self.souls     = []         # lista das almas já disparadas
        self.spawned   = 0          # contador de almas já lançadas
        self.spawn_t   = 0          # timer para o próximo disparo

        # Dispara a primeira alma imediatamente
        self._spawn_soul()

    def _spawn_soul(self):
        """Cria e adiciona uma nova alma à lista, com offset vertical para separação visual."""
        offsets = [0, -30, 30]               # deslocamentos verticais: centro, cima, baixo
        off_y   = offsets[self.spawned]      # offset desta alma específica
        soul    = HadesSoulProjectile(self.x, self.y, self.direction, offset_y=off_y)  # cria alma
        self.souls.append(soul)              # adiciona à lista
        self.spawned += 1                    # incrementa contador de almas criadas

    def update(self, enemy):
        """
        Atualiza todas as almas e dispara novas no intervalo definido.
        Desativa o gerenciador quando todas as almas sumirem.
        """
        self.spawn_t += 1   # avança timer de spawn

        # Verifica se é hora de disparar a próxima alma
        if self.spawned < self.NUM_SOULS and self.spawn_t >= self.SPAWN_DELAY:
            self._spawn_soul()    # lança próxima alma
            self.spawn_t = 0      # reseta o timer

        # Atualiza cada alma ainda ativa
        for soul in self.souls:
            if soul.active:
                soul.update(enemy)    # move e verifica colisão

        # Remove almas que já terminaram
        self.souls = [s for s in self.souls if s.active]

        # Desativa o gerenciador quando não há mais almas e todas foram disparadas
        if not self.souls and self.spawned >= self.NUM_SOULS:
            self.active = False

    def draw(self, screen):
        """Desenha todas as almas ainda ativas."""
        for soul in self.souls:
            soul.draw(screen)    # cada alma se desenha individualmente


# =========================
# ESPECIAL DO TESLA — CAMPO ELÉTRICO (ÁREA PRÓXIMA)
# Gera um campo elétrico estático ao redor do Tesla que dura alguns frames.
# Qualquer inimigo dentro do alcance recebe dano contínuo.
# Visualmente: arcos elétricos e brilho ciano/verde ao redor do personagem.
# =========================
class TeslaElectricField:
    """
    Especial do Tesla: Campo Elétrico de Alta Voltagem.
    Uma aura de eletricidade que envolve o Tesla e causa dano a qualquer inimigo próximo.
    Os arcos elétricos são gerados proceduralmente a cada frame para aparência dinâmica.
    """
    DAMAGE_PER_TICK = 2     # dano aplicado a cada frame enquanto o inimigo estiver no campo
    DURATION        = 40    # duração do campo em frames (1,5 s a 60 fps)
    RANGE           = 180   # raio do campo em pixels

    def __init__(self, x, y, direction, owner_char):
        self.active    = True           # campo ativo
        self.cx        = x             # centro X do campo (posição do Tesla)
        self.cy        = y             # centro Y do campo
        self.timer     = self.DURATION  # contador regressivo
        self._angle    = 0             # ângulo para rotação dos arcos
        self._arcs     = []            # lista de arcos elétricos gerados proceduralmente
        self._regen_t  = 0             # timer para regenerar os arcos

    def _gen_arcs(self):
        """
        Gera uma lista de pontos que formam arcos elétricos aleatórios ao redor do centro.
        Cada arco é uma linha quebrada irradiando do centro para fora.
        """
        import random                  # importado aqui para não poluir o escopo global
        self._arcs = []                # limpa arcos antigos
        for _ in range(8):             # gera 8 arcos distintos
            angle  = random.uniform(0, 2 * math.pi)   # ângulo aleatório
            length = random.randint(60, self.RANGE)    # comprimento aleatório
            pts    = [(self.cx, self.cy)]              # começa no centro
            x, y   = self.cx, self.cy
            for seg in range(5):                       # 5 segmentos por arco
                step = length / 5                      # comprimento de cada segmento
                jitter = random.uniform(-20, 20)       # desvio aleatório lateral
                x += math.cos(angle) * step + jitter  # avança na direção com ruído
                y += math.sin(angle) * step + jitter
                pts.append((int(x), int(y)))           # adiciona ponto ao arco
            self._arcs.append(pts)                     # arco concluído

    def update(self, enemy):
        """
        Atualiza o campo a cada frame.
        Regenera os arcos periodicamente e aplica dano contínuo se o inimigo estiver no alcance.
        """
        self.timer  -= 1      # decrementa duração
        self._angle  = (self._angle + 5) % 360   # rotação contínua para efeito animado
        self._regen_t += 1    # avança timer de regeneração

        # Regenera arcos a cada 3 frames para aparência caótica e elétrica
        if self._regen_t >= 3:
            self._gen_arcs()
            self._regen_t = 0

        # Calcula distância entre o centro do campo e o inimigo
        dx   = enemy.rect.centerx - self.cx     # diferença horizontal
        dy   = enemy.rect.centery - self.cy     # diferença vertical
        dist = math.hypot(dx, dy)               # distância euclidiana

        # Aplica dano contínuo se o inimigo estiver dentro do raio e não estiver bloqueando
        if dist <= self.RANGE and not enemy.blocking:
            enemy.health     = max(0, enemy.health - self.DAMAGE_PER_TICK)  # dano por frame
            enemy.hit_effect = max(enemy.hit_effect, 5)                     # efeito visual mínimo

        if self.timer <= 0:    # desativa quando o tempo acabar
            self.active = False

    def draw(self, screen):
        """
        Desenha o campo elétrico com arcos procedurais e círculos de brilho.
        """
        if not self.active:
            return

        # Opacidade baseada no tempo restante (aparece forte e vai sumindo)
        alpha = min(255, int(255 * (self.timer / self.DURATION)))

        # Superfície de brilho geral do campo (círculo ciano)
        glow_surf = pygame.Surface((self.RANGE * 2, self.RANGE * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf,
                           (0, 255, 200, int(alpha * 0.15)),          # ciano muito transparente
                           (self.RANGE, self.RANGE), self.RANGE)      # círculo cheio
        pygame.draw.circle(glow_surf,
                           (0, 200, 255, int(alpha * 0.25)),          # borda um pouco mais visível
                           (self.RANGE, self.RANGE), self.RANGE, 4)   # apenas a borda
        screen.blit(glow_surf, (self.cx - self.RANGE, self.cy - self.RANGE))  # posiciona centrado

        # Desenha cada arco elétrico gerado proceduralmente
        for pts in self._arcs:
            if len(pts) >= 2:
                # Arco mais grosso e brilhante no centro
                pygame.draw.lines(screen, (0, 255, 200, alpha), False, pts, 2)
                # Arco branco fino por cima para simular faísca
                if len(pts) >= 2:
                    pygame.draw.lines(screen, (200, 255, 255, min(255, alpha + 50)),
                                      False, pts[:3], 1)


# =========================
# PROJÉTIL GENÉRICO (MANTIDO PARA COMPATIBILIDADE)
# Usado como fallback caso um personagem não tenha especial próprio definido.
# =========================
class Projectile:
    """
    Projétil genérico que se move horizontalmente até sair da tela ou colidir com o inimigo.
    Carrega sprite da pasta do personagem ou gera um círculo colorido como fallback visual.
    """
    SPEED  = 12   # velocidade de deslocamento em pixels por frame
    DAMAGE = 50   # dano causado ao acertar
    W, H   = 80, 80   # dimensões do projétil em pixels

    def __init__(self, x, y, direction, owner_char):
        self.direction  = direction    # direção de movimento
        self.owner_char = owner_char   # personagem dono (para carregar sprite correto)
        self.active     = True         # projétil ativo
        self.rect       = pygame.Rect(x, y, self.W, self.H)  # hitbox do projétil

        # Tenta carregar sprite específico do personagem para o projétil
        anim_folder = f"{owner_char}_animations"
        sprite_path = find_asset(os.path.join(anim_folder, "special", "projectile.png"))
        if os.path.exists(sprite_path):
            raw        = pygame.image.load(sprite_path).convert_alpha()    # carrega sprite
            self.image = pygame.transform.scale(raw, (self.W, self.H))    # escala para o tamanho
        else:
            # Gera círculo colorido como fallback (cor diferente por personagem)
            cores = {"zeus": (255, 230, 50), "einstein": (80, 180, 255),
                     "hades": (180, 0, 255), "tesla": (0, 255, 200)}
            cor        = cores.get(owner_char, (255, 255, 255))            # cor do personagem
            self.image = pygame.Surface((self.W, self.H), pygame.SRCALPHA) # superfície transparente
            pygame.draw.circle(self.image, cor,
                               (self.W // 2, self.H // 2), self.W // 2)   # círculo principal
            pygame.draw.circle(self.image, (255, 255, 255, 120),
                               (self.W // 2, self.H // 2), self.W // 4)   # brilho interno

        if direction == -1:    # espelha o sprite para projétil indo para a esquerda
            self.image = pygame.transform.flip(self.image, True, False)

        self._anim_angle = 0   # ângulo de rotação para animação

    def update(self, enemy):
        """Move o projétil e verifica colisão com o inimigo e bordas da tela."""
        self.rect.x      += self.SPEED * self.direction          # move horizontalmente
        self._anim_angle  = (self._anim_angle + 6) % 360        # rotaciona visualmente

        if self.rect.right < 0 or self.rect.left > WIDTH:        # saiu da tela
            self.active = False
            return

        if self.active and self.rect.colliderect(enemy.rect):     # colidiu com inimigo
            if not enemy.blocking:
                enemy.health     = max(0, enemy.health - self.DAMAGE)  # aplica dano
                enemy.hit_effect = 20                                   # efeito de hit
            self.active = False    # projétil some ao colidir

    def is_done(self):
        """Retorna True quando o projétil não está mais ativo."""
        return not self.active

    def draw(self, screen):
        """Desenha o projétil rotacionado para dar aparência de energia girando."""
        if not self.active:
            return
        rotated = pygame.transform.rotate(self.image, self._anim_angle)  # rotaciona
        pos     = rotated.get_rect(center=self.rect.center)              # centraliza
        screen.blit(rotated, pos)                                        # desenha


# =========================
# FIGHTER
# =========================
class Fighter:
    """
    Classe principal que representa um lutador.
    Gerencia animações, movimentação, ataques, especiais e vida.
    """
    DRAW_W = 250   # largura de exibição do sprite em pixels
    DRAW_H = 280   # altura de exibição do sprite em pixels

    DOUBLE_TAP_WINDOW = 18   # janela de tempo (frames) para detectar toque duplo e acionar corrida

    def __init__(self, x, char_file, direction=1):
        self.start_x         = x             # posição X inicial (para reset)
        self.start_direction = direction      # direção inicial (para reset)
        self.char_file       = char_file      # nome do arquivo do personagem (ex: "zeus.png")
        self.frames          = {}             # dicionário de listas de frames por animação
        scale                = (self.DRAW_W, self.DRAW_H)   # tamanho de exibição

        char_key = CHAR_KEY_MAP.get(char_file)   # obtém a chave do personagem a partir do arquivo
        print(f"[Fighter] char_file='{char_file}' → char_key='{char_key}'")  # debug

        # Se não encontrou mapeamento, tenta detectar Leo por palavras-chave no nome do arquivo
        if char_key is None:
            name_lower = char_file.lower()
            if "leo" in name_lower or "leonardo" in name_lower or "professor" in name_lower:
                char_key = "leo"
                print(f"[Fighter] Leo detectado por nome: '{char_file}' → forçando char_key='leo'")

        if char_key in SEPARATE_ANIMATIONS:
            # Carrega cada animação definida em SEPARATE_ANIMATIONS para este personagem
            for anim_name, file_list in SEPARATE_ANIMATIONS[char_key].items():
                self.frames[anim_name] = [
                    pygame.transform.scale(safe_load_image(find_asset(f)), scale)
                    for f in file_list   # escala cada frame para o tamanho de exibição
                ]
        else:
            # Fallback: usa apenas a imagem estática do personagem como frame de idle
            raw = safe_load_image(find_asset(char_file))
            self.frames["idle"] = [pygame.transform.scale(raw, scale)]

        self.reset()   # inicializa todos os atributos de estado

    def reset(self):
        """
        Reinicia todos os atributos de estado do lutador.
        Chamado no início da partida e ao reiniciar o jogo.
        """
        HW, HH             = 100, 200                               # largura e altura da hitbox
        self.rect          = pygame.Rect(self.start_x, GROUND_Y - HH, HW, HH)  # hitbox posicionada no chão
        self.health        = 200                                    # vida inicial máxima
        self.vel_y         = 0                                      # velocidade vertical (para pulo/gravidade)
        self.is_jumping    = False                                   # flag de salto ativo
        self.attacking     = False                                   # flag de ataque em andamento
        self.attack_type   = None                                    # tipo do ataque atual (punch, kick, special)
        self.attack_timer  = 0                                       # frames restantes do ataque
        self.attack_rect   = None                                    # hitbox de ataque corpo-a-corpo
        self.blocking      = False                                   # flag de bloqueio ativo
        self.crouching     = False                                   # flag de agachamento ativo
        self.special_meter = 0                                       # barra especial (0–100)
        self.direction     = self.start_direction                    # direção atual do lutador
        self.hit_effect    = 0                                       # frames restantes do efeito de dano (flash vermelho)
        self.current_anim  = "idle"                                  # animação sendo exibida agora
        self.anim_frame    = 0                                       # índice do frame atual da animação
        self.anim_timer    = 0                                       # timer interno para trocar frames
        self.anim_speed    = 8                                       # frames de jogo por frame de animação
        self.running       = False                                   # flag de corrida ativa

        self._last_tap_dir   = 0     # direção do último toque detectado (para corrida)
        self._last_tap_timer = 0     # timer do último toque (para janela de duplo toque)
        self._prev_dx        = 0     # dx do frame anterior (para detectar toque inicial)
        self.projectile      = None  # projétil atual (Projectile genérico, se usado)
        self.special_effect  = None  # efeito especial atual (ZeusBeam, EinsteinShockwave, etc.)

    def _set_anim(self, name):
        """
        Troca a animação atual para `name`, reiniciando os contadores.
        Ignora se a animação não existir no dicionário de frames.
        """
        if name not in self.frames:    # animação inexistente: ignora
            return
        if self.current_anim != name:  # só troca se for diferente da atual
            self.current_anim = name
            self.anim_frame   = 0      # reinicia no primeiro frame
            self.anim_timer   = 0      # reinicia o timer

    def _tick_anim(self):
        """
        Avança a animação quadro a quadro.
        Quando chega ao último frame, comporta-se diferente por tipo de animação:
        - punch/kick/special/hit: volta para idle automaticamente
        - victory: congela no último frame
        - outros (walk, run, jump): faz loop
        """
        self.anim_timer += 1
        if self.anim_timer >= self.anim_speed:   # tempo de trocar frame
            self.anim_timer = 0
            seq = self.frames.get(self.current_anim, [])
            if seq:
                self.anim_frame += 1
                if self.anim_frame >= len(seq):   # passou do último frame
                    if self.current_anim in ("punch", "kick", "special", "hit"):
                        self._set_anim("idle")    # volta para idle após atacar/levar hit
                    elif self.current_anim == "victory":
                        self.anim_frame = len(seq) - 1   # congela no último frame
                    else:
                        self.anim_frame = 0       # loop para walk/run/jump

    def _get_frame(self):
        """Retorna o frame atual da animação em exibição, ou None se não houver."""
        seq = self.frames.get(self.current_anim, [])
        if not seq:
            return None
        return seq[min(self.anim_frame, len(seq) - 1)]   # garante não passar do limite

    def _check_double_tap(self, dx):
        """
        Detecta duplo toque na mesma direção para acionar corrida.
        Retorna True apenas quando o segundo toque na mesma direção ocorre dentro da janela de tempo.
        """
        if self._last_tap_timer > 0:
            self._last_tap_timer -= 1   # decrementa a janela de tempo

        new_tap = (dx != 0 and self._prev_dx == 0)   # detecta início de novo toque direcional
        self._prev_dx = dx                            # salva dx atual para comparação no próximo frame

        if new_tap and dx != 0:
            tap_dir = 1 if dx > 0 else -1   # direção do toque atual
            if tap_dir == self._last_tap_dir and self._last_tap_timer > 0:
                # Segundo toque na mesma direção dentro do tempo: aciona corrida
                self._last_tap_timer = 0
                return True
            else:
                # Primeiro toque (ou direção diferente): registra para aguardar o segundo
                self._last_tap_dir   = tap_dir
                self._last_tap_timer = self.DOUBLE_TAP_WINDOW

        return False

    def move(self, dx, jump, block, crouch, enemy):
        """
        Processa a movimentação do lutador:
        - Bloqueio, agachamento, corrida, caminhada, pulo
        - Aplica gravidade e mantém o personagem sobre o chão
        - Atualiza a animação conforme o estado atual
        """
        if self.health <= 0:   # personagem derrotado não se move
            return

        self.blocking  = block                                                    # atualiza flag de bloqueio
        self.crouching = crouch and not block and not self.attacking \
                         and not self.is_jumping                                  # agacha só se livre

        if self._check_double_tap(dx):   # detecta duplo toque para corrida
            self.running = True
        if dx == 0:
            self.running = False         # para de correr quando solta a tecla

        speed = 9 if self.running else 5   # velocidade de movimento (corrida > caminhada)

        if not block and not self.attacking and not self.crouching:
            old_x = self.rect.x                                                  # salva posição anterior
            new_x = old_x + (speed if dx > 0 else -speed if dx < 0 else 0)     # calcula nova posição

            new_x       = max(0, min(new_x, WIDTH - self.rect.width))           # limita às bordas da tela
            self.rect.x = new_x

            if self.rect.colliderect(enemy.rect):   # colidiu com o inimigo
                self.rect.x = old_x                 # desfaz o movimento
            elif dx != 0:
                self.direction = 1 if dx > 0 else -1   # atualiza direção do olhar

        if jump and not self.is_jumping and not self.crouching:
            self.vel_y      = -25    # impulso do pulo
            self.is_jumping = True
            self.running    = False  # não corre no ar

        self.vel_y  += 1             # gravidade constante
        self.rect.y += self.vel_y    # aplica velocidade vertical

        if self.rect.bottom >= GROUND_Y:     # chegou ao chão
            self.rect.bottom = GROUND_Y
            self.is_jumping  = False
            self.vel_y       = 0

        # Atualiza a animação com base no estado (apenas se não estiver atacando)
        if not self.attacking:
            if self.hit_effect > 0:
                self._set_anim("hit")          # animação de dano tem prioridade
            elif self.is_jumping:
                self._set_anim("jump")
            elif self.crouching:
                self._set_anim("crouch")
            elif block:
                self._set_anim("block")
            elif dx != 0:
                if self.running and "run" in self.frames:
                    self._set_anim("run")
                else:
                    self._set_anim("walk")
            else:
                self._set_anim("idle")

    def attack(self, tipo):
        """
        Inicia um ataque corpo-a-corpo (punch ou kick).
        Cria uma hitbox de ataque na frente do personagem.
        Não pode atacar se já estiver atacando, derrotado, agachado ou bloqueando.
        """
        if self.attacking or self.health <= 0 or self.crouching or self.blocking:
            return
        self.attacking    = True
        self.attack_type  = tipo
        self.attack_timer = 25                                          # duração do ataque em frames
        self._set_anim(tipo)                                            # inicia animação do ataque
        attack_x         = self.rect.centerx + (self.direction * 60)  # posição X da hitbox de ataque
        self.attack_rect = pygame.Rect(attack_x, self.rect.y + 50, 100, 50)  # hitbox de ataque

    def special(self, enemy):
        """
        Aciona o ataque especial do personagem.
        Cada personagem tem seu próprio tipo de especial:
          - Zeus:     ZeusLightningBeam  — raio horizontal que varre toda a frente
          - Einstein: EinsteinShockwave  — onda de choque que se expande a partir do personagem
          - Hades:    HadesSoulBarrage   — 3 almas disparadas sequencialmente
          - Tesla:    TeslaElectricField — campo elétrico de área ao redor do personagem
        Requer barra especial cheia (100) e personagem livre para agir.
        """
        # Verifica pré-condições: barra cheia, sem ataque ativo, vivo, sem agachar/bloquear
        if self.special_meter >= 100 and not self.attacking and self.health > 0 \
                and not self.crouching and not self.blocking:

            self.special_meter = 0          # consome a barra especial
            self.attacking     = True       # bloqueia outros ataques durante o especial
            self.attack_type   = "special"
            self.attack_timer  = 60         # duração da animação do especial em frames
            self._set_anim("special")       # inicia animação de especial do personagem

            char_key = CHAR_KEY_MAP.get(self.char_file, "")   # identifica o personagem
            if not char_key:
                name_lower = self.char_file.lower()
                if "leo" in name_lower or "leonardo" in name_lower or "professor" in name_lower:
                    char_key = "leo"

            # Posição de origem do efeito: ligeiramente à frente e acima do personagem
            fx = self.rect.centerx + (self.direction * 40)   # X de lançamento (frente do personagem)
            fy = self.rect.centery - 20                       # Y de lançamento (centro do personagem)

            # ── ZEUS: Raio em área — varre toda a frente com feixe elétrico ──
            if char_key == "zeus":
                self.special_effect = ZeusLightningBeam(
                    self.rect.centerx, self.rect.centery - 30,
                    self.direction, char_key
                )
                # O raio usa special_effect (não projectile), pois é de área e não projétil único

            # ── EINSTEIN: Onda de choque — círculos expansivos causam dano em área ──
            elif char_key == "einstein":
                self.special_effect = EinsteinShockwave(
                    self.rect.centerx, self.rect.centery,
                    self.direction, char_key
                )
                # A onda se expande a partir do Einstein e causa dano quando atinge o inimigo

            # ── HADES: Disparo de almas — 3 projéteis espectrais em sequência ──
            elif char_key == "hades":
                self.special_effect = HadesSoulBarrage(
                    fx, fy, self.direction, char_key
                )
                # O gerenciador HadesSoulBarrage cuida de disparar cada alma individualmente

            # ── TESLA: Campo elétrico — aura de dano contínuo ao redor do personagem ──
            elif char_key == "tesla":
                self.special_effect = TeslaElectricField(
                    self.rect.centerx, self.rect.centery,
                    self.direction, char_key
                )
                # O campo persiste por 90 frames e causa dano por frame a quem estiver perto

            else:
                # Fallback para personagens não mapeados: usa o projétil genérico
                self.projectile = Projectile(fx, fy, self.direction, char_key)

    def update(self, enemy):
        """
        Atualiza o estado do lutador a cada frame:
        - Avança animação
        - Decrementa efeito de dano
        - Atualiza projétil genérico (fallback)
        - Atualiza efeito especial (Zeus, Einstein, Hades, Tesla)
        - Processa colisão de ataque corpo-a-corpo
        - Gerencia timer de ataque
        - Detecta derrota
        """
        self._tick_anim()              # avança animação
        if self.hit_effect > 0:
            self.hit_effect -= 1       # decrementa timer do efeito visual de dano

        # =========================
        # PROJÉTIL GENÉRICO (fallback)
        # Usado apenas para personagens sem especial próprio definido.
        # =========================
        if self.projectile:
            was_active = self.projectile.active          # estado antes do update
            self.projectile.update(enemy)                # move e verifica colisão

            # Carrega bônus de barra especial quando o projétil acerta o inimigo
            if was_active and not self.projectile.active and enemy.hit_effect > 0:
                self.special_meter = min(100, self.special_meter + 25)

            if self.projectile.is_done():                # projétil encerrado
                self.projectile = None                   # remove da memória

        # =========================
        # EFEITO ESPECIAL (Zeus/Einstein/Hades/Tesla)
        # Cada especial tem seu próprio update que controla dano e duração.
        # =========================
        if hasattr(self, "special_effect") and self.special_effect:
            self.special_effect.update(enemy)   # atualiza o efeito especial ativo

            # Após o efeito terminar, carrega um bônus de barra especial
            if not self.special_effect.active:
                # O especial acertou (se o inimigo tomou hit_effect), ganha barra extra
                if enemy.hit_effect > 0:
                    self.special_meter = min(100, self.special_meter + 20)
                self.special_effect = None      # remove o efeito da memória

        # =========================
        # ATAQUE CORPO-A-CORPO (punch / kick)
        # =========================
        if self.attacking:
            self.attack_timer -= 1              # decrementa duração do ataque
            seq = self.frames.get(self.current_anim, [])
            if seq:
                hit_frame = len(seq) // 2       # frame do meio é onde o golpe "conecta"
                if self.anim_frame == hit_frame and self.attack_rect:
                    if self.attack_rect.colliderect(enemy.rect) and not enemy.blocking:
                        # Calcula dano conforme o tipo de ataque
                        dano = (10 if self.attack_type == "punch"
                                else 15 if self.attack_type == "kick"
                                else 0)         # especial não usa attack_rect
                        if dano > 0:
                            enemy.health       = max(0, enemy.health - dano)         # aplica dano
                            enemy.hit_effect   = 15                                  # efeito de hit
                            self.special_meter = min(100, self.special_meter + 25)   # ganha barra especial
                    self.attack_rect = None     # hitbox de ataque usada uma vez apenas

            if self.attack_timer <= 0:          # ataque encerrou
                self.attacking   = False
                self.attack_rect = None
                self._set_anim("idle")          # volta para idle

        # Quando a vida chega a zero, congela na animação de vitória (do adversário)
        if self.health <= 0 and self.current_anim != "victory":
            self._set_anim("victory")

    def draw(self, screen):
        """
        Desenha o lutador na tela:
        - Aplica o espelhamento correto conforme a direção
        - Desenha flash vermelho ao tomar dano
        - Desenha projétil genérico (se ativo)
        - Desenha efeito especial (se ativo)
        """
        frame = self._get_frame()    # obtém o frame atual da animação
        if not frame:
            return

        char_key = CHAR_KEY_MAP.get(self.char_file, "")
        if not char_key:
            name_lower = self.char_file.lower()
            if "leo" in name_lower or "leonardo" in name_lower or "professor" in name_lower:
                char_key = "leo"
        # Zeus é o único personagem cujos sprites nativamente olham para a esquerda
        sprites_facing_left = {"zeus"}
        should_flip = (self.direction == 1) if char_key in sprites_facing_left \
                      else (self.direction == -1)   # define se precisa espelhar

        img = pygame.transform.flip(frame, should_flip, False)        # aplica espelhamento
        pos = img.get_rect(centerx=self.rect.centerx,
                           bottom=self.rect.bottom)                    # alinha ao chão
        screen.blit(img, pos)                                         # desenha o sprite

        # Flash vermelho sobreposto quando o personagem está levando dano
        if self.hit_effect > 0:
            flash = pygame.Surface(self.rect.size, pygame.SRCALPHA)  # superfície do flash
            flash.fill((255, 100, 100, 90))                           # vermelho semi-transparente
            screen.blit(flash, self.rect.topleft)                    # desenha sobre o personagem

        # Desenha projétil genérico (fallback, raramente usado)
        if self.projectile:
            self.projectile.draw(screen)

        # Desenha o efeito especial do personagem (Zeus raio, Einstein onda, etc.)
        if hasattr(self, "special_effect") and self.special_effect:
            self.special_effect.draw(screen)


# =========================
# UI
# =========================

def draw_health_bar(screen, x, y, health):
    """
    Desenha a barra de vida de um personagem.
    Fundo vermelho escuro + preenchimento verde proporcional à vida restante + borda branca.
    """
    W, H = 400, 25                                                              # dimensões da barra
    pygame.draw.rect(screen, (80, 0, 0),      (x, y, W, H))                   # fundo vermelho escuro
    pygame.draw.rect(screen, (0, 200, 0),     (x, y, int(max(0, health) / 200 * W), H))  # vida atual
    pygame.draw.rect(screen, (255, 255, 255), (x, y, W, H), 2)                # borda branca


def draw_special_bar(screen, x, y, value):
    """
    Desenha a barra de especial de um personagem.
    Fica azul enquanto carrega e muda para dourado quando está cheia (100%).
    """
    W, H = 250, 12                                                              # dimensões da barra
    pygame.draw.rect(screen, (30, 30, 30),    (x, y, W, H))                   # fundo escuro
    cor = (255, 220, 0) if value >= 100 else (0, 150, 255)                    # dourado se cheio, azul se carregando
    pygame.draw.rect(screen, cor,             (x, y, int(value / 100 * W), H))  # preenchimento
    pygame.draw.rect(screen, (255, 255, 255), (x, y, W, H), 1)                # borda fina branca


def draw_timer(screen, font, seconds_left):
    """
    Desenha o timer central do round.
    Fica vermelho quando restam 10 segundos ou menos.
    """
    color  = (255, 80, 80) if seconds_left <= 10 else (255, 230, 0)   # muda de cor no final
    txt    = font.render(str(max(0, seconds_left)), True, color)       # texto do timer
    shadow = font.render(str(max(0, seconds_left)), True, (0, 0, 0))  # sombra preta
    cx = WIDTH // 2                                                    # centro horizontal da tela
    screen.blit(shadow, shadow.get_rect(center=(cx + 2, 34)))         # sombra ligeiramente deslocada
    screen.blit(txt,    txt.get_rect(center=(cx, 32)))                 # texto principal


def draw_round_banner(screen, font_big, text, alpha):
    """
    Desenha o banner de round (ex: "ROUND 1") com fundo escuro semi-transparente.
    Usado na abertura do round com efeito de aparecimento/desaparecimento.
    """
    surf = pygame.Surface((WIDTH, 120), pygame.SRCALPHA)
    surf.fill((0, 0, 0, min(200, alpha)))                              # fundo preto semi-transparente
    screen.blit(surf, (0, HEIGHT // 2 - 60))
    txt = font_big.render(text, True, (255, 230, 0))                   # texto dourado
    txt.set_alpha(min(255, alpha))                                      # aplica transparência ao texto
    screen.blit(txt, txt.get_rect(center=(WIDTH // 2, HEIGHT // 2)))   # centraliza na tela


def draw_controls_hint(screen, font):
    """
    Exibe os controles de cada jogador na parte inferior da tela.
    Apenas informativo, sempre visível durante a partida.
    """
    p1 = "P1: A/D=andar  AA/DD=correr  W=pular  S=agachar  SHIFT=defender  F=soco  R=chute  T=especial"
    p2 = "P2: ←/→=andar  ←←/→→=correr  ↑=pular  ↓=agachar  KP0=defender  KP1=soco  KP2=chute  KP3=especial"
    s1 = font.render(p1, True, (200, 200, 200))   # texto do jogador 1
    s2 = font.render(p2, True, (200, 200, 200))   # texto do jogador 2
    screen.blit(s1, (10, HEIGHT - 44))            # posição: canto inferior esquerdo, segunda linha de baixo
    screen.blit(s2, (10, HEIGHT - 22))            # posição: última linha


def make_fallback_bg():
    """
    Gera um fundo procedural gradiente para quando nenhum asset de fundo for encontrado.
    Gradiente azul-escuro no topo, chão marrom na base.
    """
    surf = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        t = y / HEIGHT                                                          # proporção 0→1
        pygame.draw.line(surf,
                         (int(20+t*30), int(10+t*20), int(60+t*40)),           # cor gradiente
                         (0, y), (WIDTH, y))                                   # linha horizontal
    pygame.draw.rect(surf, (50, 35, 20), (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y))  # chão marrom
    pygame.draw.rect(surf, (80, 60, 30), (0, GROUND_Y, WIDTH, 6))             # linha do chão mais clara
    return surf


# =========================
# GAME LOOP
# =========================
def game_loop(screen, clock, p1_char, p2_char):
    """
    Loop principal da partida.
    Gerencia entrada, física, lógica de jogo, HUD e renderização.
    Retorna o próximo estado do jogo ("menu", "quit", ou nova chamada recursiva para revanche).
    """
    font_hud  = pygame.font.SysFont("Arial", 28, bold=True)   # fonte para o HUD (vida, especial)
    font_big  = pygame.font.SysFont("Arial", 72, bold=True)   # fonte grande para timer e banners
    font_med  = pygame.font.SysFont("Arial", 40, bold=True)   # fonte média para tela de fim de jogo
    font_tiny = pygame.font.SysFont("Arial", 14)              # fonte pequena para os controles

    # Tenta carregar o fundo em vários nomes possíveis de arquivo
    bg = None
    for name in ["fundo_guerra.png", "fundo.png", "background.png", "arena.png"]:
        path = find_asset(name)
        if os.path.exists(path):
            try:
                bg = pygame.transform.scale(pygame.image.load(path).convert(), (WIDTH, HEIGHT))
                print(f"Fundo carregado: {path}")
                break
            except Exception as e:
                print(f"Erro: {e}")
    if bg is None:
        bg = make_fallback_bg()   # usa o fundo gerado proceduralmente como fallback

    # Cria os dois lutadores com seus respectivos personagens e posições
    player1 = Fighter(200, p1_char, direction=1)    # jogador 1: lado esquerdo, olhando para a direita
    player2 = Fighter(900, p2_char, direction=-1)   # jogador 2: lado direito, olhando para a esquerda

    ROUND_TIME   = 99        # tempo do round em segundos
    fps          = 60        # frames por segundo alvo
    frame_count  = 0         # contador de frames (usado para o timer)
    game_over    = False     # flag de fim de jogo
    winner_text  = ""        # texto exibido ao fim (quem ganhou)
    seconds_left = ROUND_TIME  # segundos restantes

    # Banner de início de round com 3 fases: aparece → fica visível → some → libera jogo
    banner_text  = "ROUND 1"
    banner_phase = "show"     # fase atual do banner
    banner_alpha = 0          # opacidade atual do banner (0 = invisível, 255 = opaco)
    banner_timer = fps * 2    # duração visível do banner (2 segundos)

    while True:
        frame_count += 1   # incrementa o contador a cada frame

        # Processa eventos do sistema (fechar janela, teclas pressionadas)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"                   # fecha o jogo
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"               # volta ao menu principal
                if game_over and event.key == pygame.K_r:
                    return game_loop(screen, clock, p1_char, p2_char)  # revanche
                if game_over and event.key == pygame.K_m:
                    return "menu"               # volta ao menu após game over

        keys = pygame.key.get_pressed()   # captura todas as teclas pressionadas neste frame

        if not game_over:
            # ── Entradas do Jogador 1 ──
            dx1     = (-1 if keys[pygame.K_a] else 0) + (1 if keys[pygame.K_d] else 0)  # direção horizontal
            jump1   = keys[pygame.K_w]          # pular
            block1  = keys[pygame.K_LSHIFT]     # bloquear
            crouch1 = keys[pygame.K_s]          # agachar
            if keys[pygame.K_f]: player1.attack("punch")       # soco
            if keys[pygame.K_r]: player1.attack("kick")        # chute
            if keys[pygame.K_t]: player1.special(player2)      # especial (usa barra cheia)

            # ── Entradas do Jogador 2 ──
            dx2     = (-1 if keys[pygame.K_LEFT] else 0) + (1 if keys[pygame.K_RIGHT] else 0)
            jump2   = keys[pygame.K_UP]
            block2  = keys[pygame.K_KP0]
            crouch2 = keys[pygame.K_DOWN]
            if keys[pygame.K_KP1]: player2.attack("punch")
            if keys[pygame.K_KP2]: player2.attack("kick")
            if keys[pygame.K_KP3]: player2.special(player1)

            # Só processa física e lógica depois que o banner de round sumiu completamente
            if banner_phase == "done":
                player1.move(dx1, jump1, block1, crouch1, player2)   # move jogador 1
                player2.move(dx2, jump2, block2, crouch2, player1)   # move jogador 2
                player1.update(player2)                               # atualiza estado do jogador 1
                player2.update(player1)                               # atualiza estado do jogador 2

                # Calcula tempo restante com base nos frames passados
                seconds_left = max(0, ROUND_TIME - frame_count // fps)

                # Fim de jogo por tempo esgotado
                if seconds_left == 0 and not game_over:
                    game_over = True
                    if   player1.health > player2.health: winner_text = "PLAYER 1 WINS!"
                    elif player2.health > player1.health: winner_text = "PLAYER 2 WINS!"
                    else:                                  winner_text = "EMPATE!"

                # Fim de jogo por nocaute
                if player1.health <= 0 and not game_over:
                    game_over = True; winner_text = "PLAYER 2 WINS! KO!"
                elif player2.health <= 0 and not game_over:
                    game_over = True; winner_text = "PLAYER 1 WINS! KO!"

        # ── RENDERIZAÇÃO ──
        screen.blit(bg, (0, 0))   # desenha o fundo primeiro (base de tudo)
        player1.draw(screen)      # desenha jogador 1 (sprite + efeitos)
        player2.draw(screen)      # desenha jogador 2 (sprite + efeitos)

        # ── HUD do Jogador 1 (canto superior esquerdo) ──
        draw_health_bar(screen,  20, 20, player1.health)         # barra de vida
        draw_special_bar(screen, 20, 50, player1.special_meter)  # barra especial
        screen.blit(font_hud.render("P1", True, (255, 80, 80)), (20, 65))  # rótulo P1
        if player1.special_meter >= 100:
            screen.blit(font_hud.render("★ ESPECIAL!", True, (255, 220, 0)), (20, 88))  # aviso de especial disponível

        # ── HUD do Jogador 2 (canto superior direito) ──
        draw_health_bar(screen,  WIDTH-420, 20, player2.health)
        draw_special_bar(screen, WIDTH-270, 50, player2.special_meter)
        screen.blit(font_hud.render("P2", True, (80, 120, 255)), (WIDTH-420, 65))
        if player2.special_meter >= 100:
            screen.blit(font_hud.render("★ ESPECIAL!", True, (255, 220, 0)), (WIDTH-420, 88))

        if not game_over:
            draw_timer(screen, font_big, seconds_left)   # timer central (só quando a partida está ativa)

        draw_controls_hint(screen, font_tiny)   # hint de controles sempre visível

        # ── Banner de início de round ──
        if banner_phase == "show":
            banner_alpha = min(255, banner_alpha + 20)     # aumenta opacidade gradualmente
            draw_round_banner(screen, font_big, banner_text, banner_alpha)
            banner_timer -= 1                              # decrementa tempo visível
            if banner_timer <= 0:
                banner_phase = "fade"                      # passou o tempo: começa a sumir

        elif banner_phase == "fade":
            banner_alpha = max(0, banner_alpha - 10)       # diminui opacidade gradualmente
            if banner_alpha > 0:
                draw_round_banner(screen, font_big, banner_text, banner_alpha)
            else:
                banner_phase = "done"                      # sumiu completamente: libera o jogo
                frame_count  = 0                           # zera contador para o timer começar do 99

        # ── Tela de Fim de Jogo ──
        if game_over:
            ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            ov.fill((0, 0, 0, 140))                                             # overlay escuro semi-transparente
            screen.blit(ov, (0, 0))
            tw = font_big.render(winner_text, True, (255, 230, 0))             # texto do vencedor (dourado)
            sh = font_big.render(winner_text, True, (0, 0, 0))                 # sombra do texto
            screen.blit(sh, sh.get_rect(center=(WIDTH//2+3, HEIGHT//2-37)))   # sombra deslocada
            screen.blit(tw, tw.get_rect(center=(WIDTH//2,   HEIGHT//2-40)))   # texto principal
            hint = font_med.render("R: Revanche   M: Menu   ESC: Sair",
                                   True, (200, 200, 200))                      # opções pós-jogo
            screen.blit(hint, hint.get_rect(center=(WIDTH//2, HEIGHT//2+40)))

        pygame.display.flip()   # envia o frame renderizado para a tela
        clock.tick(fps)         # limita a velocidade ao FPS definido