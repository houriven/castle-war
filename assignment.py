#-----------------------------------------------------------------------------
# Name:        Assignment Template (assignment.py)
# Purpose:     A description of your program goes here.
#
# Author:      Your Name
# Created:     13-Sept-2020
# Updated:     13-Sept-2020
#-----------------------------------------------------------------------------
#I think this project deserves a level 4+ because it goes above requirement
#
#Features Added:
#   different type of ally and enemy units(different types of attack, counters)
#   Victory and defeat page
#   Scrolling background
#   menu page
#   instruction page
#   ally castle and enemy castle (win and lose condition)
#   musics for menu, playing, victory, and defeat
#   pause interface
#   reset game
#   gold system
#   population system
#   respawn of enemy and summon ally
#   Quit, back, retry button
#   Boss
#   unit moving and attack images
#-----------------------------------------------------------------------------
import pygame

def main():
    #-----------------------------Setup------------------------------------------------------#
    """ Set up the game and run the main game loop """
    pygame.init()      # Prepare the pygame module for use
    pygame.mixer.init()
    clock = pygame.time.Clock()  #Force frame rate to be slower

    # Create surface of (width, height), and its window.
    width = 720   
    length = 1280
    screen = pygame.display.set_mode((length, width))

    #game state
    game_state = "menu"
    running = True


    #-----------------------------Program Variable Initialization----------------------------#
    #Load images
    playing_background = pygame.image.load("images/playing background.jpg").convert() # In game background
    playing_background = pygame.transform.scale(playing_background, (1280, 720))

    base = pygame.image.load("images/base.png") # Base image
    base = pygame.transform.scale(base, (350, 350))

    enemy_base = pygame.image.load("images/Enemy base.png") # Enemy base image
    enemy_base = pygame.transform.scale(enemy_base, (350, 350))
    
    menu = pygame.image.load("images/menu.png") # menu background
    menu = pygame.transform.scale(menu, (1280, 720))

    title = pygame.image.load("images/title.png") # defeat background
    title = pygame.transform.scale(title, (250, 250))

    defeat_background = pygame.image.load("images/defeat.png") # defeat background
    defeat_background = pygame.transform.scale(defeat_background, (1280, 720))

    victory_background = pygame.image.load("images/victory.png") # defeat background
    victory_background = pygame.transform.scale(victory_background, (1280, 720))

    instruction_button = pygame.image.load("images/instruction.png") # instruction button
    instruction_button = pygame.transform.scale(instruction_button, (300, 101))

    instruction_page = pygame.image.load("images/instruction page.png") # instruction button
    instruction_page = pygame.transform.scale(instruction_page, (1280, 720))

    back_button= pygame.image.load("images/back button.png") # instruction button
    back_button = pygame.transform.scale(back_button, (200, 150))

    pause_button = pygame.image.load("images/pause button. png.webp") # pause button
    pause_button = pygame.transform.scale(pause_button, (75, 75))

    pause = pygame.image.load("images/pause.png") # pause interface
    pause = pygame.transform.scale(pause, (500, 600))

    gold = pygame.image.load("images/gold.png") # gold image
    gold = pygame.transform.scale(gold, (60, 60))

    board = pygame.image.load("images/board.png") # board cover gold and population
    board = pygame.transform.scale(board, (250, 175))

    population = pygame.image.load("images/population.png") # population image
    population = pygame.transform.scale(population, (60,60))

    info = pygame.image.load("images/info.png") # Info image
    info = pygame.transform.scale(info, (90,90))

    swordman_summon_button = pygame.image.load("images/sword man.png") # 
    swordman_summon_button = pygame.transform.scale(swordman_summon_button, (100, 100))

    knight_summon_button =  pygame.image.load("images/knight .png") # knight summon button
    knight_summon_button = pygame.transform.scale(knight_summon_button, (100, 100))

    archer_summon_button = pygame.image.load("images/archer.png") # archer summon button
    archer_summon_button = pygame.transform.scale(archer_summon_button, (100, 100))

    goldenkngiht_summon_button = pygame.image.load("images/golden knight.png") 
    goldenkngiht_summon_button = pygame.transform.scale(goldenkngiht_summon_button, (100, 100))

    mage_summon_button = pygame.image.load("images/mage.png") # mage summon button
    mage_summon_button = pygame.transform.scale(mage_summon_button, (100, 100))

    #--------------------------Sword man image-----------------------#
    swordman_moving1 = pygame.image.load("images/swordman moving 1.png") # Swordman
    swordman_moving1 = pygame.transform.scale(swordman_moving1, (270, 270))

    swordman_attack1 = pygame.image.load("images/swordman attack 1.png") # Swordman
    swordman_attack1 = pygame.transform.scale(swordman_attack1, (270, 270))

    #--------------------------Archer image-----------------------#
    archer_moving1 = pygame.image.load("images/archer moving 1.png")
    archer_moving1 = pygame.transform.scale(archer_moving1, (250, 250))

    archer_attack1 = pygame.image.load("images/archer attack 1.png")
    archer_attack1 = pygame.transform.scale(archer_attack1, (240, 240))
    
    arrow_image = pygame.image.load("images/arrow.png")
    arrow_image = pygame.transform.scale(arrow_image, (250, 250))

    #--------------------------Mage image-----------------------#
    mage_moving1 = pygame.image.load("images/mage moving 1.png")
    mage_moving1 = pygame.transform.scale(mage_moving1, (250, 250))

    mage_attack1 = pygame.image.load("images/mage cast 1.png")
    mage_attack1 = pygame.transform.scale(mage_attack1, (250, 250))

    fire_zone  = pygame.image.load("images/fire.png")
    fire_zone  = pygame.transform.scale(fire_zone , (250, 250))

    #-------------------------- Knight image-----------------------#
    knight_moving1 = pygame.image.load("images/knight moving 1.png")
    knight_moving1 = pygame.transform.scale(knight_moving1, (300, 300))

    knight_attack1 = pygame.image.load("images/knight attack 1.png")
    knight_attack1 = pygame.transform.scale(knight_attack1, (300, 300))

    #--------------------------Golden Knight image-----------------------#
    goldenknight_moving1 = pygame.image.load("images/golden knight moving 1.png")
    goldenknight_moving1 = pygame.transform.scale(goldenknight_moving1, (300, 300))

    goldenknight_attack1 = pygame.image.load("images/golden knight attack 1.png")
    goldenknight_attack1 = pygame.transform.scale(goldenknight_attack1, (300, 300))

    goldenknight_attack2 = pygame.image.load("images/golden knight attack 2.png")
    goldenknight_attack2 = pygame.transform.scale(goldenknight_attack2, (300, 300))

    #--------------------------Dark Knight image-----------------------#
    darkknight_moving1 = pygame.image.load("images/dark knight moving 1.png")
    darkknight_moving1 = pygame.transform.scale(darkknight_moving1, (300, 300))

    darkknight_attack1 = pygame.image.load("images/dark knight attack 1.png")
    darkknight_attack1 = pygame.transform.scale(darkknight_attack1, (300, 300))

    darkknight_attack2 =  pygame.image.load("images/dark knight attack 2 .png")
    darkknight_attack2 = pygame.transform.scale(darkknight_attack2, (300, 300))

    #--------------------------Dark sword/archer man image-----------------------#
    Dark_sword_archer_moving1 = pygame.image.load("images/dark sword archer man moving 1.png")
    Dark_sword_archer_moving1 = pygame.transform.scale(Dark_sword_archer_moving1, (250,250))

    Dark_sword_archer_attack1 = pygame.image.load("images/dark sword archer man attack 1.png") #melee attack
    Dark_sword_archer_attack1 = pygame.transform.scale(Dark_sword_archer_attack1, (250,250))

    Dark_sword_archer_attack2 = pygame.image.load("images/dark sword archer man attack 2.png") #melee attack
    Dark_sword_archer_attack2 = pygame.transform.scale(Dark_sword_archer_attack2, (250,250)) #range attack

    enemy_arrow_image = pygame.image.load("images/enemy arrow.png")
    enemy_arrow_image = pygame.transform.scale(enemy_arrow_image, (250, 250))

    #----------------------------Iron Bulwark image--------------------------#
    iron_bulwark_moving1 = pygame.image.load("images/iron bulwark moving 1.png")
    iron_bulwark_moving1 = pygame.transform.scale(iron_bulwark_moving1, (250,250))

    iron_bulwark_attack1 = pygame.image.load("images/iron bulwark attacking 1.png")
    iron_bulwark_attack1 = pygame.transform.scale(iron_bulwark_attack1, (250,250))

    #--------------------------Thunder caller image-----------------------#
    storm_caller_moving1 = pygame.image.load("images/storm caller moving 1.png")
    storm_caller_moving1 = pygame.transform.scale(storm_caller_moving1, (250, 250))

    storm_caller_attack1 = pygame.image.load("images/storm caller attack 1.png")
    storm_caller_attack1 = pygame.transform.scale(storm_caller_attack1, (250, 250))

    thunder = pygame.image.load("images/thunder.png")
    thunder = pygame.transform.scale(thunder, (250, 250))

    #----------------------------Iron Executioner image--------------------------#
    iron_executioner_moving1 = pygame.image.load("images/iron executioner moving 1.png")
    iron_executioner_moving1 = pygame.transform.scale(iron_executioner_moving1, (250, 250))

    iron_executioner_attack1 = pygame.image.load("images/iron executioner attack 1.png")
    iron_executioner_attack1 = pygame.transform.scale(iron_executioner_attack1, (250, 250))

    #----------------------------Dark king image--------------------------#
    dark_king_moving1 = pygame.image.load("images/dark king moving 1.png")
    dark_king_moving1 = pygame.transform.scale(dark_king_moving1, (400, 400))

    dark_king_attack1 = pygame.image.load("images/dark king attack 1.png")
    dark_king_attack1 = pygame.transform.scale(dark_king_attack1, (400, 400))

    dark_king_attack2 = pygame.image.load("images/dark king attack 2.png")
    dark_king_attack2 = pygame.transform.scale(dark_king_attack2, (400, 400))


    # --------------------------------Variable --------------------------------#
    # Declare global variables so they can be accessed across functions
    global fire_zones, gold_number, population_number, player_base_hp, enemy_base_hp
    global enemies, allies, arrows, current_time, dark_spawned, camera_x
    global dark_knight_spawn_timer, dark_sword_archer_spawn_timer, storm_caller_spawn_timer, iron_executioner_spawn_timer, iron_bulwark_spawn_timer

    bg_width = 1280  # width of one background image 
    scroll_speed = 20  # How fast the background scrolls when the camera moves
    world_left_limit = 0  # farthest left the camera can scroll
    world_right_limit = 2560   # farthest right 
    camera_x = 0  # start at the leftmost position
    font = pygame.font.SysFont("Arial", 50) # Text font
    gold_number = 0 # Player gold
    last_gold_time = pygame.time.get_ticks() # timestamp for tracking gold updates
    population_number = 0   # population      
    player_base_hp = 1000   # health of the player's base
    enemy_base_hp = 5000    # health of the enemy base (e.g., a boss fortress) 

    # Create empty lists to hold game entities
    enemies = []                  # list of all enemy units
    allies = []                   # list of all player-controlled units
    arrows = []                   # list of all projectiles in the game
    fire_zones = []               # list for areas that trigger special effects (like fire)

    # Check if boss has spawned
    dark_spawned = False

    # Define two smaller fonts
    big_font = pygame.font.SysFont("Arial", 20)
    small_font = pygame.font.SysFont("arial", 16)

    # Define color 
    black = (0, 0, 0)

    # Track the current music playing 
    global current_music
    current_music = None

    # List of background music tracks used during game
    playing_tracks = ["images/game bgm.mp3", "images/game bgm2.mp3"]
    track_index = 0  # index of music list

    #instruction text
    instructions = [
    ("Controls", big_font),
    ("• Move screen - Place your mouse on the edge of screen to move left or right", small_font),
    ("• Click to summon ally unit", small_font),
    ("• ESC – Pause / Resume Game", small_font),
    ("Gameplay Objective", big_font),
    ("• Defend your base from waves of enemies.", small_font),
    ("• Destory enemy base.", small_font),
    ("• Earn gold by defeating enemies.", small_font),
    ("Notes", big_font),
    ("• Gold gain increases as time goes!!!", small_font),
    ("• Enemy team doesn't have AOE other than the dark king!", small_font),
    ("• Only your mages do AOE damage.", small_font),
    ]


    # Reset the game
    def reset_game():
        global gold_number, enemy_base_hp, player_base_hp, current_music
        global population_number, enemies, allies, arrows, fire_zones
        global dark_spawned, current_time, last_gold_time, camera_x, track_index 
        global dark_knight_spawn_timer, dark_sword_archer_spawn_timer, storm_caller_spawn_timer, iron_executioner_spawn_timer, iron_bulwark_spawn_timer
        
        gold_number = 0
        population_number = 0
        enemy_base_hp = 5000
        player_base_hp = 1000
        enemies.clear()
        allies.clear()
        arrows.clear()
        fire_zones.clear()
        current_time = 0
        dark_spawned = False
        last_gold_time = pygame.time.get_ticks()
        camera_x = 0
        current_music = None
        track_index = 0
        iron_bulwark_spawn_timer = 0
        dark_knight_spawn_timer = 0
        dark_sword_archer_spawn_timer = 0
        storm_caller_spawn_timer = 0
        iron_executioner_spawn_timer = 0

    #-----------------------------Arms class---------------------------------------------#
    #--------------------------Swordman-----------------------#
    class sword_man:
        def __init__(self, x, y, move_images, attack_images):
            # Initialize position
            self.x = x
            self.y = y
            self.move_images = move_images          # List of images when moving
            self.attack_images = attack_images      # List of images when attacking
            self.images = move_images               # Current image list (starts as moving)
            self.speed = 0                          # Movement speed, changes if attacking
            self.hp = 250                           # Health points
            self.attack_damage = 30                 # Damage dealt on attack
            self.is_attacking = False               # Whether currently attacking
            self.attack_cooldown = 60               # Cooldown between attacks (in frames)
            self.attack_timer = 0                   # Timer to track cooldown

            
            self.golden = False                     # Not golden knight

        # Movement 
        def move(self):
            global enemy_base_hp
            self.is_attacking = False  # not attacking

            # Check for nearby enemies and attack if close enough
            for enemy in enemies:
                if abs(self.x - enemy.x) < 100:  # If enemy is within 100 pixels
                    self.is_attacking = True
                    self.speed = 0  # Stop moving to attack
                    if self.attack_timer == 0:  # Only attack if cooldown is over
                        enemy.hp -= self.attack_damage
                        self.attack_timer = self.attack_cooldown  # Reset cooldown
                    break  # Attack only one enemy at a time

            # If close to enemy base, attack it
            if self.x >= enemy_base_world_x - 150:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    enemy_base_hp -= self.attack_damage
                    self.attack_timer = self.attack_cooldown

            else:
                self.speed = 4.75  # Reset speed

            # Move forward if not attacking
            if not self.is_attacking:
                self.x += self.speed                # + going from right to left

            # Reduce attack cooldown timer
            if self.attack_timer > 0:
                self.attack_timer -= 1

        # Draw the unit to the screen based on camera position
        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x  # Adjust x-position based on camera scroll

            # Change image set depending on attack status
            if self.is_attacking:
                if self.attack_timer < 10:
                    self.images = self.move_images  # Slight delay after attack
                else:
                    self.images = self.attack_images
            else:
                self.images = self.move_images

            # Draw the current image (just the first frame for now)
            screen.blit(self.images[0], (screen_x, self.y))

    # Load Swordman animation frames
    swordman_images = [swordman_moving1]             # List of moving images (can add more)
    swordman_attack_images = [swordman_attack1]      # List of attack images (can add more)

    #--------------------------Archer-----------------------#
    class archer:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images 
            self.attack_images = attack_images  
            self.speed = 4
            self.hp = 90
            self.is_attacking = False
            self.attack_cooldown = 60  
            self.attack_timer = 0
            self.golden = False

        def move(self):
            global arrows
            self.is_attacking = False

            for enemy in enemies:
                if abs(self.x - enemy.x) < 700:  # shooting range
                    self.is_attacking = True
                    self.speed = 0
                    if self.attack_timer == 0:
                        arrow = Arrow(self.x + 100, self.y - 25) # arrow position
                        arrows.append(arrow)                     # add arrow
                        self.attack_timer = self.attack_cooldown
                    break

            if self.x >= enemy_base_world_x - 750:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    arrow = Arrow(self.x + 100, self.y - 25)
                    arrows.append(arrow)
                    self.attack_timer = self.attack_cooldown
            else:
                self.speed = 4  

            if not self.is_attacking:
                self.x += self.speed  

            if self.attack_timer > 0:
                self.attack_timer -= 1

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 50:
                    self.images = self.move_images
                else:
                    self.images = self.attack_images
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))

    archer_images = [archer_moving1]
    archer_attack_images = [archer_attack1]

    #--------------------------Arrow--------------------------#
    class Arrow:
        def __init__(self, x, y):
            self.x = x
            self.y = y
            self.start_x = x 
            self.speed = 10
            self.damage = 25
            self.active = True  
            self.image = arrow_image

        def update(self):
            global enemy_base_hp
            self.x += self.speed  

            # Check collision with enemies
            for enemy in enemies:
                if abs(self.x - enemy.x) < 20:
                    enemy.hp -= self.damage
                    self.active = False  
                    break

            if self.x >= enemy_base_world_x - 120:
                enemy_base_hp -= self.damage
                self.active = False
                return
            
            if abs(self.x - self.start_x) > 700:
                self.active = False

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x
            screen.blit(self.image, (screen_x, self.y))
    

    #--------------------------Mage-----------------------#
    
    class mage:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images         
            self.attack_images = attack_images     
            self.images = move_images              
            self.speed = 3.75
            self.hp = 50
            self.is_attacking = False
            self.attack_cooldown = 240
            self.attack_timer = 0
            self.golden = False

        def move(self):
            global fire_zones, enemy_base_hp
            self.is_attacking = False

            # Check if enemy in range
            for enemy in enemies:
                if abs(self.x - enemy.x) < 700:
                    self.is_attacking = True
                    self.speed = 0
                    if self.attack_timer == 0:
                        fire = FireZone(enemy.x, self.y + 65)       # init fire
                        fire_zones.append(fire)                     # add fire
                        self.attack_timer = self.attack_cooldown
                    break

            # Check if enemy base is in range
            if self.x >= enemy_base_world_x - 750:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    fire = FireZone(self.x + 680, self.y + 65)
                    fire_zones.append(fire)
                    self.attack_timer = self.attack_cooldown

            if not self.is_attacking:
                self.speed = 3.75
                self.x += self.speed

            # Handle attack cooldown
            if self.attack_timer > 0:
                self.attack_timer -= 1

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking and self.attack_timer >= 200:
                self.images = self.attack_images
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))

    mage_images = [mage_moving1]
    mage_attack_images = [mage_attack1]

     #--------------------------Fire zone-----------------------#
    class FireZone:
        global enemy_base_hp
        def __init__(self, x, y):
            self.x = x
            self.y = y
            self.width = 250
            self.height = 250
            self.duration = 120         # Duration
            self.damage_per_tick = 5    # Damage per click
            self.active = True          # Appear if active equal true
            self.image = fire_zone  

        def update(self):
           
            if self.duration > 0:       
                self.duration -= 1      # Decrease duration time
            else:
                self.active = False

            # Deal damage to enemy units currently within the fire zone's area
            for enemy in enemies:
                if self.x - self.width <= enemy.x <= self.x + self.width:
                    enemy.hp -= self.damage_per_tick

            # Deal damage to the enemy base if it's within the fire zone's area
            if self.x - self.width <= enemy_base_world_x <= self.x + self.width:
                global enemy_base_hp
                enemy_base_hp -= self.damage_per_tick
                

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x
            screen.blit(self.image, (screen_x, self.y))
    

    #--------------------------Knight----------------------#
    class knight:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images         
            self.attack_images = attack_images
            self.images = move_images              
            self.speed = 0
            self.hp = 600
            self.attack_damage = 335
            self.is_attacking = False
            self.attack_cooldown = 95
            self.attack_timer = 0
            self.golden = False

        def move(self):
            global enemy_base_hp
            self.is_attacking = False

            for enemy in enemies:
                if abs(self.x - enemy.x) < 150:
                    self.is_attacking = True
                    self.speed = 0
                    if self.attack_timer == 0:
                        enemy.hp -= self.attack_damage
                        self.attack_timer = self.attack_cooldown
                    break

            if self.x >= enemy_base_world_x - 250:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    enemy_base_hp -= self.attack_damage
                    self.attack_timer = self.attack_cooldown

            else:
                self.speed = 10

            if not self.is_attacking:
                self.x += self.speed

            if self.attack_timer > 0:
                self.attack_timer -= 1

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 70:
                    self.images = self.move_images
                else:
                    self.images = self.attack_images
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))

    knight_images = [knight_moving1]
    knight_attack_images = [knight_attack1]

    #--------------------------Golden Knight----------------------#
    class golden_knight:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images      
            self.attack_images = attack_images 
            self.images = move_images           
            self.speed = 0
            self.hp = 4000
            self.attack_damage = 500
            self.is_attacking = False
            self.attack_cooldown = 180
            self.attack_timer = 0
            self.attack_index = 0  # index for attack images
            self.golden = True  # is golden knight

        def move(self):
            global enemy_base_hp
            self.is_attacking = False

           # Loop through all enemy units
            for enemy in enemies:
               
                if abs(self.x - enemy.x) < 200:
                    self.is_attacking = True  
                    self.speed = 0 

                
                    if self.attack_timer == 0:
                        if self.attack_index == 2:  # On every third attack (special attack), deal extra damage
                            enemy.hp -= self.attack_damage + 1000
                            print(enemy.hp)  # Debug print enemy HP
                        elif self.attack_index < 2: # Normal attack
                            enemy.hp -= self.attack_damage
                            print(enemy.hp)  # Debug print enemy HP
                            if enemy.hp > 0:  # If the enemy is still alive and is not a "darkking", knock them back
                                if not enemy.darkking:
                                    enemy.x += 350  # Knockback effect

                        self.attack_timer = self.attack_cooldown

                        # Move to the next attack animation frame (loops through attack images)
                        self.attack_index = (self.attack_index + 1) % len(self.attack_images)

                    break  

            if self.x >= enemy_base_world_x - 250:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    if self.attack_index  == 2:
                            enemy_base_hp -= self.attack_damage + 1000
                    elif self.attack_index < 2:
                        enemy_base_hp  -= self.attack_damage
                            
                    self.attack_timer = self.attack_cooldown
                    self.attack_index = (self.attack_index + 1) % len(self.attack_images)
            else:
                self.speed = 4.8

            if not self.is_attacking:
                self.x += self.speed

            if self.attack_timer > 0:
                self.attack_timer -= 1      

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 155:
                    self.images = self.move_images  
                else:
                    # Show current attack image index
                    index = (self.attack_index - 1)
                    self.images = [self.attack_images[index]]
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))


    golden_knight_images = [goldenknight_moving1]
    golden_knight_attack_images = [goldenknight_attack1, goldenknight_attack1, goldenknight_attack2]

    
    #---------------------------------Enemy Arms class---------------------------------------------#
    #--------------------------Dark Knight----------------------#
    class DarkKnight:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images
            self.attack_images = attack_images
            self.images = move_images  
            self.speed = 0
            self.hp = 2000
            self.attack_damage = 1000
            self.is_attacking = False
            self.attack_cooldown = 120  
            self.attack_timer = 0
            self.attack_index = 0
            self.darkking = False       # not dark king
         

        def move(self):
            global player_base_hp 
            self.is_attacking = False

            # Check for ally to attack
            for ally in allies:
                if abs(self.x - ally.x) < 100:      # - attack left ally
                    self.is_attacking = True
                    self.speed = 0
                    if self.attack_timer == 0:
                        if ally.golden:            # if ally is golden knight, deal 50% of is damage
                            ally.hp -= self.attack_damage * 0.5
                            print (ally.hp)
                        else:
                            ally.hp -= self.attack_damage
                            print (ally.hp)
                            if self.attack_index == 0: # if attack index is 0, knock back ally if is still alive after hit
                                if ally.hp > 0:
                                    ally.x -= 350

                        self.attack_timer = self.attack_cooldown

                        # Switch attack frame each time it attacks
                        self.attack_index = (self.attack_index + 1) % len(self.attack_images)
                    break

          
            if self.x <= player_base_world_x + 250:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    player_base_hp -= self.attack_damage
                    self.attack_timer = self.attack_cooldown

                    # Switch attack image on each new attack
                    self.attack_index = (self.attack_index + 1) % len(self.attack_images)

            else:
                self.speed = 6  

            if not self.is_attacking:
                self.x -= self.speed            # - going from right to left

          
            if self.attack_timer > 0:
                self.attack_timer -= 1


        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 90:
                    self.images = self.move_images 
                else:
                    # Show current attack frame
                    index = (self.attack_index-1)
                    self.images = [self.attack_images[index]]
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))

    dark_knight_spawn_timer = 0
    dark_knight_spawn_interval = 3240
        
    dark_knight_images = [darkknight_moving1]
    dark_knight_attack_images = [darkknight_attack2, darkknight_attack1, darkknight_attack1]

    #--------------------------Dark sword/archer man----------------------#
    class dark_sword_archer_man:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images
            self.attack_images = attack_images
            self.images = move_images  
            self.speed = 0
            self.hp = 200
            self.attack_damage = 30
            self.is_attacking = False
            self.attack_cooldown = 60 
            self.attack_timer = 0
            self.attack_index = 0
            self.darkking = False
         

        def move(self):
            global player_base_hp 
            self.is_attacking = False

            # Check for ally to attack
            for ally in allies:

                # Check if the ally is within ranged attack range (500 pixels)
                if abs(self.x - ally.x) < 100:      # melee range
                    self.is_attacking = True
                    self.attack_target_type = "melee"  # Set the target type to melee
                    self.speed = 0
                    if self.attack_timer == 0:
                        if ally.golden:
                            ally.hp -= self.attack_damage * 0.5
                            print (ally.hp)
                            
                        else:
                            ally.hp -= self.attack_damage
                            print (ally.hp)
                            
                        self.attack_timer = self.attack_cooldown
                        break

                # Else check if the ally is within ranged attack range (500 pixels)
                elif abs(self.x - ally.x) < 500:  # shooting range
                    self.is_attacking = True
                    self.attack_target_type = "ranged"  # Set the target type to ranged
                    self.speed = 0
                    if self.attack_timer == 0:
                        enemy_arrow = EnemyArrow(self.x - 100, self.y - 25) 
                        enemy_arrows.append(enemy_arrow)                    # fire arrow
                        self.attack_timer = self.attack_cooldown
                        break

            if self.x <= player_base_world_x + 550:
                self.is_attacking = True
                self.attack_target_type = "ranged"
                self.speed = 0
                if self.attack_timer == 0:
                    enemy_arrow = EnemyArrow(self.x - 100, self.y - 25)
                    enemy_arrows.append(enemy_arrow)
                    self.attack_timer = self.attack_cooldown

            else:
                self.speed = 4  

            if not self.is_attacking:
                self.x -= self.speed

            if self.attack_timer > 0:
                self.attack_timer -= 1


        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 30:
                    self.images = self.move_images  
                else:
                    if self.attack_target_type == "melee":      # Display first attack image if target is melee
                        self.images = [self.attack_images[0]]
                    else:
                        self.images = [self.attack_images[1]]   # Else display range attack image
                    
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))

    dark_sword_archer_spawn_timer = 0
    dark_sword_archer_spawn_interval = 300
    
    dark_sword_archer_moving_images = [Dark_sword_archer_moving1]
    dark_sword_archer_attack_images = [Dark_sword_archer_attack1, Dark_sword_archer_attack2]

    #--------------------------Enemy Arrow----------------------#
    enemy_arrows = []
    class EnemyArrow:
        def __init__(self, x, y):
            self.x = x
            self.y = y
            self.start_x = x 
            self.speed = 10
            self.damage = 30
            self.active = True  
            self.image = enemy_arrow_image

        def update(self):
            global player_base_hp
            self.x -= self.speed  

            # Check collision with enemies
            for ally in allies:
                if abs(self.x - ally.x) < 20:
                    if ally.golden:
                            ally.hp -= self.damage * 0.5
                            self.active = False  
                            print (ally.hp)
                            break
                    else:
                        ally.hp -= self.damage
                        self.active = False  
                        print (ally.hp)
                        break

            if self.x <= player_base_world_x + 150 :
                player_base_hp -= self.damage
                self.active = False
                return
            
            if abs(self.x - self.start_x) > 500:
                self.active = False

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x
            screen.blit(self.image, (screen_x, self.y))
        

    #-------------------------storm caller----------------------------#
    class storm_caller:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images
            self.attack_images = attack_images
            self.images = move_images  # default to moving
            self.speed = 0
            self.hp = 400
            self.attack_damage = 300
            self.is_attacking = False
            self.attack_cooldown = 300  # cooldown in frames
            self.attack_timer = 0
            self.attack_index = 0
            self.darkking = False
         

        def move(self):
            global player_base_hp 
            self.is_attacking = False

            target_ally = None      # Variable to store the chosen target ally
            max_distance = -1       # Decreasing from max_distance to the furthest one

            for ally in allies:
                distance = self.x - ally.x
                if distance < 1500:                 # Only consider allies within 1500 pixels to the left
                    if distance > max_distance:     # if range distance is greater than the furthest distance
                        max_distance = distance     # Update max distance to the furthest ally found
                        target_ally = ally          # Update target to the furthest valid ally

            # If found, attack the furthest one
            if target_ally:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    Thunders = storm(target_ally.x, target_ally.y - 150)
                    storms.append(Thunders)                              # Add Thunder
                    self.attack_timer = self.attack_cooldown

            # Check if close to base
            if self.x <= player_base_world_x + 750:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    Thunders= storm(self.x - 600, self.y - 200)
                    storms.append(Thunders)
                    self.attack_timer = self.attack_cooldown
                    

            else:
                self.speed = 2.5  # Move if not attacking an ally or base

            if not self.is_attacking:
                self.x -= self.speed

            if self.attack_timer > 0:
                self.attack_timer -= 1


        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 240:
                    self.images = self.move_images  
                else:
                    index = (self.attack_index-1)
                    self.images = [self.attack_images[index]]
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))
    
    storm_caller_spawn_timer = 0
    storm_caller_spawn_interval = 4550
    
    storm_caller_moving_images = [storm_caller_moving1]
    storm_caller_attack_images = [storm_caller_attack1]
    
    #----------------------Storm--------------------------#
    storms = []
    class storm:
        global player_base_hp
        def __init__(self, x, y):
            self.x = x
            self.y = y
            self.width = 250
            self.height = 250
            self.duration = 120                 # image duration
            self.damage= 300
            self.active = True  
            self.image = thunder  
            self.has_damaged = False            # only deal damge of the time for the ally within the area

        def update(self):
            if not self.has_damaged:
                for ally in allies:
                    if self.x - self.width <= ally.x <= self.x + self.width:
                        if ally.golden:
                            ally.hp -= self.damage * 0.5
                            print (ally.hp)
                        else:
                            ally.hp -= self.damage
                            print (ally.hp)
                        self.has_damaged = True  # only deal damge of the time
                        break
                
                if self.x - self.width <= player_base_world_x <= self.x + self.width:
                    global player_base_hp
                    player_base_hp -=  self.damage
                    self.has_damaged = True
                
            self.duration -= 1                    # Decrease image duration
            if self.duration <= 0:                # Expire image when duration equal zero
                self.active = False 

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x
            screen.blit(self.image, (screen_x, self.y))

   #-------------------------iron_executioner----------------------------#
    class iron_executioner:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images
            self.attack_images = attack_images
            self.images = move_images  
            self.speed = 0
            self.hp = 700
            self.attack_damage = 800
            self.is_attacking = False
            self.attack_cooldown = 180  
            self.attack_timer = 0
            self.attack_index = 0
            self.darkking = False
         

        def move(self):
            global player_base_hp 
            self.is_attacking = False

            for ally in allies:
                if abs(self.x - ally.x) < 150:
                    self.is_attacking = True
                    self.speed = 0
                    if self.attack_timer == 0:
                        ally.hp -= self.attack_damage
                        print(ally.hp)
                        self.attack_timer = self.attack_cooldown

                       
                    break

            if self.x <= player_base_world_x + 325:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    player_base_hp -= self.attack_damage
                    self.attack_timer = self.attack_cooldown

            else:
                self.speed = 4.25  

            if not self.is_attacking:
                self.x -= self.speed

       
            if self.attack_timer > 0:
                self.attack_timer -= 1

        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 130:
                    self.images = self.move_images  
                else:
                    index = (self.attack_index-1)
                    self.images = [self.attack_images[index]]
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))
    
    iron_executioner_spawn_timer = 0
    iron_executioner_spawn_interval = 5520
    
    iron_executioner_moving_images = [iron_executioner_moving1]
    iron_executioner_attack_images = [iron_executioner_attack1]

    #--------------------Iron Bulwark----------------------------#
    class iron_bulwark:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images
            self.attack_images = attack_images
            self.images = move_images  
            self.speed = 0
            self.hp = 1500
            self.attack_damage = 20
            self.is_attacking = False
            self.attack_cooldown = 120  
            self.attack_timer = 0
            self.attack_index = 0
            self.darkking = False
         

        def move(self):
            global player_base_hp 
            self.is_attacking = False

          
            for ally in allies:
                if abs(self.x - ally.x) < 100:
                    self.is_attacking = True
                    self.speed = 0
                    if self.attack_timer == 0:
                        if ally.golden:
                            ally.hp -= self.attack_damage * 0.5
                            print (ally.hp)
                            
                        else:
                            ally.hp -= self.attack_damage
                            print (ally.hp)
                        
                        self.attack_timer = self.attack_cooldown

                    break

          
            if self.x <= player_base_world_x + 275:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    player_base_hp -= self.attack_damage
                    self.attack_timer = self.attack_cooldown


            else:
                self.speed = 3.5 

            if not self.is_attacking:
                self.x -= self.speed

           
            if self.attack_timer > 0:
                self.attack_timer -= 1


        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 80:
                    self.images = self.move_images  
                else:
                    
                    index = (self.attack_index)
                    self.images = [self.attack_images[index]]
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))
    
    iron_bulwark_spawn_timer = 0
    iron_bulwark_spawn_interval = 1800
    
    iron_bulwark_moving_images = [iron_bulwark_moving1]
    iron_bulwark_attack_images = [iron_bulwark_attack1]

    #-------------------------Dark King----------------------------#
    class dark_king:
        def __init__(self, x, y, move_images, attack_images):
            self.x = x
            self.y = y
            self.move_images = move_images
            self.attack_images = attack_images
            self.images = move_images  
            self.speed = 0
            self.hp = 50000
            self.attack_damage = 1000
            self.is_attacking = False
            self.attack_cooldown = 170  
            self.attack_timer = 0
            self.attack_index = 0
            self.darkking = True        # is dark king

        def move(self):
            global player_base_hp 
            self.is_attacking = False

         
            for ally in allies:
                if abs(self.x - ally.x) < 150:
                    self.is_attacking = True
                    self.speed = 0
                    if self.attack_timer == 0:
                        if self.attack_index == 2:   # Special attack on every 3rd hit
                            for target in allies:
                                if abs(self.x - target.x) <= 300:    # Hit all allies within a 300-pixel radius
                                    target.hp -= self.attack_damage + 2000   # Deal massive area damage
                        
                        else:
                            ally.hp -= self.attack_damage
                            print (ally.hp)
                        
                        self.attack_timer = self.attack_cooldown    
                        self.attack_index = (self.attack_index + 1) % len(self.attack_images)   # Cycle to next attack frame
                    break

            if self.x <= player_base_world_x + 250:
                self.is_attacking = True
                self.speed = 0
                if self.attack_timer == 0:
                    player_base_hp -= self.attack_damage
                    self.attack_timer = self.attack_cooldown

            else:
                self.speed = 1.75  

            if not self.is_attacking:
                self.x -= self.speed

            if self.attack_timer > 0:
                self.attack_timer -= 1


        def draw(self, screen, camera_x):
            screen_x = self.x - camera_x

            if self.is_attacking:
                if self.attack_timer < 130:
                    self.images = self.move_images  
                else:
                    index = (self.attack_index-1)
                    self.images = [self.attack_images[index]]
            else:
                self.images = self.move_images

            screen.blit(self.images[0], (screen_x, self.y))
    
    dark_king_moving_images = [dark_king_moving1]
    dark_king_attack_images = [dark_king_attack1, dark_king_attack1, dark_king_attack2]
     

    #--------------------------------------------------------Main Program Loop---------------------------------------------------#
    while running:   

        #-----------------------------Setting---------------------------------------------#
        mouse_x, mouse_y = pygame.mouse.get_pos()  # Get the current position of the mouse
        print(mouse_x, mouse_y)  # Print mouse position (for debugging purposes)

        events = pygame.event.get()  # Get all pending events from the event queue
        clock.tick(60)  # Limit the frame rate to 60 FPS
        current_time = pygame.time.get_ticks()  # Get the current time in milliseconds since pygame.init()

        # Handle key events
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:  # If a key is pressed
                if event.key == pygame.K_ESCAPE:  # If the ESC key is pressed
                    if game_state == "playing":  # Pause the game if it's currently playing
                        game_state = "paused"
                    elif game_state == "paused":  # Resume the game if it's currently paused
                        game_state = "playing"

        
        pygame.mixer.music.set_volume(1) # Set the music volume to full

        # Handle music playback based on game state
        if game_state == "playing":
            # If current music is not already "playing" or music is not playing, load and play the game tracks
            if current_music != "playing" or not pygame.mixer.music.get_busy():
                pygame.mixer.music.load(playing_tracks[track_index])  # Load next track in the playing list
                pygame.mixer.music.play()  # Play the track
                current_music = "playing"  # Mark the current music state as "playing"
                track_index = (track_index + 1) % len(playing_tracks)  # Move to next track in the list (loop around)

        elif game_state == "menu" and current_music != "menu":
            # Load and play the menu background music if not already playing
            pygame.mixer.music.load("images/menu bgm.mp3")
            pygame.mixer.music.play(-1)  # Loop the menu music indefinitely
            current_music = "menu"  # Mark the current music state as "menu"

        elif game_state == "victory" and current_music != "victory":
            # Load and play victory background music
            pygame.mixer.music.load("images/victory bgm.mp3")
            pygame.mixer.music.play(-1)  # Loop the victory music indefinitely
            current_music = "victory"  # Mark the current music state as "victory"

        elif game_state == "defeat" and current_music != "defeat":
            # Load and play defeat background music
            pygame.mixer.music.load("images/defeat bgm.mp3")
            pygame.mixer.music.play(-1)  # Loop the defeat music indefinitely
            current_music = "defeat"  # Mark the current music state as "defeat"

        #-----------------------------Event Handling-----------------------------------------#
        for event in events:
            if event.type == pygame.QUIT: 
                running = False   #  leave game loop

        #---------------------------------Menu---------------------------------------------#
        if game_state == "menu":
            # Draw the menu background and buttons
            screen.blit(menu, (0, 0))  # Draw the main menu background at the top-left corner
            screen.blit(instruction_button, (135, 552))  # Draw the instruction button
            screen.blit(title, (62, 58))  # Draw the game title image

            # Define clickable button areas using pygame.Rect
            start_button_rect = pygame.Rect(453, 439, 391, 100)         # Start button area
            quit_button_rect = pygame.Rect(845, 556, 294, 102)          # Quit button area
            instruction_button_rect = pygame.Rect(135, 552, 300, 101)   # Instruction button area

            # Check if any button was clicked
            for event in events:  # Iterate over all captured events
                if event.type == pygame.MOUSEBUTTONUP:  # Check if the mouse button was released
                    # Start the game if the user clicks the start button
                    if start_button_rect.collidepoint(mouse_x, mouse_y):
                        game_state = "playing"

                    # Quit the game if the user clicks the quit button
                    if quit_button_rect.collidepoint(mouse_x, mouse_y):
                        running = False  # Set the game loop condition to false to exit

                    # Show instructions if the user clicks the instruction button
                    if instruction_button_rect.collidepoint(mouse_x, mouse_y):
                        game_state = "instruction"
            
        #-----------------------------In game---------------------------------------------#
        if game_state == "playing":

            # Check if the player's base HP has reached 0
            if player_base_hp <= 0:
                game_state = "defeat"  # Set game state to defeat

            # Check if the enemy's base HP has reached 0
            if enemy_base_hp <= 0:
                game_state = "victory"  # Set game state to victory

            # Check if the mouse is inside the screen and near the left or right edges
            # Scroll the camera accordingly to keep the player centered in view
            if pygame.mouse.get_focused():
                if mouse_x < 50 and camera_x > world_left_limit:
                    camera_x -= scroll_speed  # Scroll camera left
                elif mouse_x > length - 50 and camera_x < world_right_limit:
                    camera_x += scroll_speed  # Scroll camera right

            # Draw the tiling background based on camera position
            bg_start_x = -(camera_x % bg_width)
            screen.blit(playing_background, (bg_start_x, 0))
            screen.blit(playing_background, (bg_start_x - bg_width, 0))
            screen.blit(playing_background, (bg_start_x + bg_width, 0))

            # Draw player's base
            player_base_world_x = 0
            player_base_screen_x = player_base_world_x - camera_x
            screen.blit(base, (player_base_screen_x, 305))  # Draw player base
            hp_text = font.render(f"{player_base_hp}/1000", True, (255, 0, 0))  # Player base HP text
            screen.blit(hp_text, (player_base_world_x - camera_x + 45, 228))

            # Draw enemy base
            enemy_base_world_x = 3500
            enemy_base_screen_x = enemy_base_world_x - camera_x
            screen.blit(enemy_base, (enemy_base_screen_x, 305))  # Draw enemy base
            enemy_hp_text = font.render(f"{enemy_base_hp}/5000", True, (255, 0, 0))  # Enemy base HP text
            screen.blit(enemy_hp_text, (enemy_base_world_x - camera_x + 45, 228))

            # Draw pause button in top-right corner
            screen.blit(pause_button, (1160, 30))
            pause_button_rect = pygame.Rect(1160, 30, 75, 75)
            for event in events: 
                if event.type == pygame.MOUSEBUTTONUP:
                    if pause_button_rect.collidepoint(mouse_x, mouse_y):
                        game_state = "paused"  # Pause game when button clicked

            # Draw resource board under gold and population
            screen.blit(board, (0, 0))

            # Draw population icon and population count
            screen.blit(population, (22, 95)) 
            population_text = font.render(f"{population_number}/20", True, (255, 255, 255))
            screen.blit(population_text, (100, 95))  # Show current population

            # Draw info button
            screen.blit(info, (1040, 25))

            # Update and draw all enemies
            for enemy in enemies:
                enemy.move()
                enemy.draw(screen, camera_x)

            # Update and draw all allies
            for ally in allies:
                ally.move()
                ally.draw(screen, camera_x)

            # Remove dead allies and reduce population count
            for ally in allies[:]:  
                if ally.hp <= 0:
                    allies.remove(ally)
                    population_number -= 1

            # Remove dead enemies and award gold based on game time
            for enemy in enemies[:]:  
                if enemy.hp <= 0:
                    enemies.remove(enemy)
                    if enemy.darkking:
                        gold_number += 10000  # Special bonus for killing boss
                    elif current_time/1000 > 300:
                        gold_number += 2000
                    elif current_time/1000 > 240:
                        gold_number += 1600
                    elif current_time/1000 > 180:
                        gold_number += 1000
                    elif current_time/1000 > 120:
                        gold_number += 800
                    elif current_time/1000 > 60:
                        gold_number += 600
                    else:
                        gold_number += 400

            # Update, remove, and draw arrows
            for arrow in arrows[:]:
                arrow.update()
                if not arrow.active:
                    arrows.remove(arrow)
                else:
                    arrow.draw(screen, camera_x)

            # Update, remove, and draw fire zones
            for zone in fire_zones[:]:
                zone.update()
                if not zone.active:
                    fire_zones.remove(zone)
                else:
                    zone.draw(screen, camera_x)

            # Update, remove, and draw enemy arrows
            for enemy_arrow in enemy_arrows[:]:
                enemy_arrow.update()
                if not enemy_arrow.active:
                    enemy_arrows.remove(enemy_arrow)
                else:
                    enemy_arrow.draw(screen, camera_x)

            # Update, remove, and draw storm effects (Thunders)
            for Thunders in storms[:]:
                Thunders.update()
                if not Thunders.active:
                    storms.remove(Thunders)
                else:
                    Thunders.draw(screen, camera_x)


            #---------------------------------Arms Summons----------------------------------------------------#
            # ------------- Swordman summon -------------------#
            # Draw the summon button for the Swordman
            screen.blit(swordman_summon_button, (300, 20))
            swordman_summon_rect = pygame.Rect(300, 20, 100, 100)

            # Draw the price of the Swordman unit
            price_text1 = font.render("300", True, (255, 255, 0))
            screen.blit(price_text1, (310, 125))

            # Check for mouse click on Swordman button
            for event in events:
                if event.type == pygame.MOUSEBUTTONUP:
                    if swordman_summon_rect.collidepoint(mouse_x, mouse_y) and gold_number >= 300 and population_number < 20:
                        gold_number -= 300
                        population_number += 1
                        allies.append(sword_man(100, 400, swordman_images, swordman_attack_images))  # Summon Swordman

            # ---------------- Archer summon ------------------#
            screen.blit(archer_summon_button, (450, 20))
            archer_summon_rect = pygame.Rect(450, 20, 100, 100)

            price_text2 = font.render("400", True, (255, 255, 0))
            screen.blit(price_text2, (460, 125))

            for event in events:
                if event.type == pygame.MOUSEBUTTONUP:
                    if archer_summon_rect.collidepoint(mouse_x, mouse_y) and gold_number >= 400 and population_number < 20:
                        gold_number -= 400
                        population_number += 1
                        allies.append(archer(100, 420, archer_images, archer_attack_images))  # Summon Archer

            # ------------------ Mage summon ----------------#
            screen.blit(mage_summon_button, (600, 20))
            mage_summon_rect = pygame.Rect(600, 20, 100, 100)

            price_text3 = font.render("1000", True, (255, 255, 0))
            screen.blit(price_text3, (590, 125))

            for event in events:
                if event.type == pygame.MOUSEBUTTONUP:
                    if mage_summon_rect.collidepoint(mouse_x, mouse_y) and gold_number >= 1000 and population_number < 20:
                        gold_number -= 1000
                        population_number += 1
                        allies.append(mage(100, 420, mage_images, mage_attack_images))  # Summon Mage

            # ------------------ Knight summon ----------------#
            screen.blit(knight_summon_button, (750, 20))
            knight_summon_rect = pygame.Rect(750, 20, 100, 100)

            price_text4 = font.render("1500", True, (255, 255, 0))
            screen.blit(price_text4, (743, 125))

            for event in events:
                if event.type == pygame.MOUSEBUTTONUP:
                    if knight_summon_rect.collidepoint(mouse_x, mouse_y) and gold_number >= 1500 and population_number < 20:
                        gold_number -= 1500
                        population_number += 1
                        allies.append(knight(100, 380, knight_images, knight_attack_images))  # Summon Knight

            # ------------------ Golden Knight summon ----------------#
            screen.blit(goldenkngiht_summon_button, (900, 20))
            golden_knight_summon_rect = pygame.Rect(900, 20, 100, 100)

            price_text5 = font.render("3000", True, (255, 255, 0))
            screen.blit(price_text5, (895, 125))

            for event in events:
                if event.type == pygame.MOUSEBUTTONUP:
                    if golden_knight_summon_rect.collidepoint(mouse_x, mouse_y) and gold_number >= 3000 and population_number < 20:
                        gold_number -= 3000
                        population_number += 1
                        allies.append(golden_knight(50, 370, golden_knight_images, golden_knight_attack_images))  # Summon Golden Knight


            #-----------------------------Enemy Arms Summons----------------------------------------------------#
            # ------------------Dark Knight summon ----------------#
            # Increment the spawn timer for Dark Knights
            dark_knight_spawn_timer += 1

            # Check if it's time to spawn a enemy
            if dark_knight_spawn_timer >= dark_knight_spawn_interval:
                enemies.append(DarkKnight(3500, 380, dark_knight_images, dark_knight_attack_images))
                dark_knight_spawn_timer = 2760  #Set timer to 2760 instead of 0 to quicker or delay next spawn
            
            # ------------------Dark sword archer man summon ----------------#
            dark_sword_archer_spawn_timer += 1

            if dark_sword_archer_spawn_timer >= dark_sword_archer_spawn_interval:
                enemies.append(dark_sword_archer_man(3500, 420, dark_sword_archer_moving_images,  dark_sword_archer_attack_images ))
                dark_sword_archer_spawn_timer = - 120
                
            # ------------------Storm caller summon ----------------#
            storm_caller_spawn_timer += 1

            if storm_caller_spawn_timer >= storm_caller_spawn_interval:
                enemies.append(storm_caller(3500, 420, storm_caller_moving_images, storm_caller_attack_images ))
                storm_caller_spawn_timer = 4050

            # ------------------iron excuioner summon ----------------#
            iron_executioner_spawn_timer += 1

            if iron_executioner_spawn_timer >= iron_executioner_spawn_interval:
                enemies.append(iron_executioner(3500, 420, iron_executioner_moving_images,iron_executioner_attack_images ))
                iron_executioner_spawn_timer = 5060

            # ------------------Iron Bulwark summon ----------------#
            iron_bulwark_spawn_timer += 1

            if iron_bulwark_spawn_timer >= iron_bulwark_spawn_interval:
                enemies.append(iron_bulwark(3500, 420, iron_bulwark_moving_images,iron_bulwark_attack_images ))
                iron_bulwark_spawn_timer = 1440

            # ------------------Dark King summon ----------------#
            if enemy_base_hp <= 2000 and not dark_spawned:
                enemies.append(dark_king(3500, 267, dark_king_moving_images, dark_king_attack_images ))
                for ally in allies:
                    ally.x -= 1500
                dark_spawned = True  

            #-----------------------------Gold System---------------------------------------------#
            # Display gold icon and current gold amount on screen
            screen.blit(gold, (22,26)) # Gold image
            gold_text = font.render(f"{gold_number}", True, (255, 215, 0))  # Gold tex
            screen.blit(gold_text, (100, 30)) # Gold number

            # Passive gold income system: +20 gold every second
            current_time = pygame.time.get_ticks()
            if current_time - last_gold_time >= 1000:  # 1000 ms = 1 second
                gold_number += 20
                last_gold_time = current_time # reset last gold time


       # --------------------------------- Defeat Interface ---------------------------------------------#
        if game_state == "defeat":
            screen.blit(defeat_background, (0, 0))  # Show defeat screen background

            # Define the clickable buttons for retry and quit
            retry_button_rect = pygame.Rect(101, 548, 322, 86)
            quit_button_rect2 = pygame.Rect(845, 548, 342, 86)

            for event in events: 
                if event.type == pygame.MOUSEBUTTONUP:
                    # If retry is clicked, reset the game and return to menu
                    if retry_button_rect.collidepoint(mouse_x, mouse_y):
                        reset_game()
                        game_state = "menu"

                    # If quit is clicked, exit the game loop
                    if quit_button_rect2.collidepoint(mouse_x, mouse_y):
                        running = False


        # --------------------------------- Victory Interface ---------------------------------------------#
        if game_state == "victory":
            screen.blit(victory_background, (0, 0))  # Show victory screen background

            # Define the continue and quit buttons
            continue_button_rect = pygame.Rect(101, 536, 322, 91)
            quit_button_rect3 = pygame.Rect(840, 538, 327, 88)

            for event in events: 
                if event.type == pygame.MOUSEBUTTONUP:
                    # Continue: reset and return to main menu
                    if continue_button_rect.collidepoint(mouse_x, mouse_y):
                        reset_game()
                        game_state = "menu"

                    # Quit game
                    if quit_button_rect3.collidepoint(mouse_x, mouse_y):
                        running = False


        # --------------------------------- Instruction Interface ---------------------------------------------#
        if game_state == "instruction":
            screen.blit(instruction_page, (0, 0))  # Show instruction background
            screen.blit(back_button, (0, 582))  # Display the back button

            back_button_rect = pygame.Rect(0, 582, 200, 150)  # Define back button area

            for event in events: 
                if event.type == pygame.MOUSEBUTTONUP:
                    # Go back to menu when back button is clicked
                    if back_button_rect.collidepoint(mouse_x, mouse_y):
                        game_state = "menu"

            # Display each line of instructions on the screen
            y = 200
            for line, font_to_use in instructions:
                text = font_to_use.render(line, True, black)
                screen.blit(text, (325, y))
                y += 35  # Vertical spacing between lines


        # --------------------------------- Pause Interface ---------------------------------------------#
        if game_state == "paused":
            screen.blit(pause, (400, 50))  # Show pause screen banner or image

            # Define pause menu buttons
            retry_button_rect = pygame.Rect(495, 268, 309, 85)
            back_button_rect = pygame.Rect(495, 373, 309, 85)
            menu_button_rect = pygame.Rect(495, 486, 309, 85)

            for event in events: 
                if event.type == pygame.MOUSEBUTTONUP:
                    # Retry button: restart game and music
                    if retry_button_rect.collidepoint(mouse_x, mouse_y):
                        reset_game()
                        game_state = "playing"
                        pygame.mixer.music.load("images/game bgm.mp3")
                        pygame.mixer.music.play(-1)  # Loop background music
                        current_music = "playing"

                    # Back to gameplay without resetting
                    if back_button_rect.collidepoint(mouse_x, mouse_y):
                        game_state = "playing"

                    # Return to main menu
                    if menu_button_rect.collidepoint(mouse_x, mouse_y):
                        reset_game()
                        game_state = "menu"
                        


        # Now the surface is ready, tell pygame to display it!
        pygame.display.flip()
        
        clock.tick(60) #Force frame rate to be slower


    pygame.quit()     # Once we leave the loop, close the window.

main()
