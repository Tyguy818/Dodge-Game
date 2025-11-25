import pygame, time, random, pics
pygame.font.init() #initialize the font module

WIDTH, HEIGHT = 1000, 800   # initialize the width and height of the window
WIN = pygame.display.set_mode((WIDTH, HEIGHT))  # set the window size
pygame.display.set_caption("Space Invaders")  # set the window title

BG = pygame.transform.scale(pygame.image.load('pics/bg.jpeg'), (WIDTH, HEIGHT))  # load the background image

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 80
PLAYER_VEL = 5

STAR_WIDTH = 15
STAR_HEIGHT = 20
STAR_VEL = 5

FONT = pygame.font.SysFont("comicsans", 30) #create a font object using system font and size 30

def draw(player, elapsed_time, stars):
    WIN.blit(BG, (0, 0)) #use blit to draw the background image at (0,0)

    time_text = FONT.render(f"Time: {round(elapsed_time)}s", 1, "white") #create a text object using the font object
                                                                        #f string is used to embed the elapsed time into the text
    WIN.blit(time_text, (10, 10)) #draw the text at (10,10)

    pygame.draw.rect(WIN, "blue", player) #draw the player rectangle (color, rectangle)

    for star in stars:
        pygame.draw.rect(WIN, "red", star)
    
    pygame.display.update() #update the display



#need loop to run window
def main():
    run = True

    player = pygame.Rect(300, HEIGHT - PLAYER_HEIGHT, 
                                PLAYER_WIDTH, HEIGHT) #create a rectangle for the player
    
    clock = pygame.time.Clock() #create a clock object to control the fps
    start_time = time.time() #get the start time
    elapsed_time = 0 #initialize the elapsed time

    star_add_increment = 2000   #add a star every 2000 milliseconds
    star_count = 0 #initialize the star count

    stars = [] #create a list to store the stars that are already drawn
    hit = False #initialize the hit variable


    while run:
        star_count += clock.tick(60) #clock.tick returns the number of milliseconds since the last clock tick
        elapsed_time =time.time() - start_time #get the elapsed time

        if star_count > star_add_increment:
            for _ in range(3):
                star_x = random.randint(0, WIDTH - STAR_WIDTH)  #get a random x coordinate for the star between 0 and the width of the window
                                                                #subtract the width of the star so that the star is fully visible
                star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT) #create a rectangle for the star 
                stars.append(star) #add the star to the list

            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0


        for event in pygame.event.get():#check pygame.events for quit event and break loop if found
            if event.type == pygame.QUIT:
                run = False
                break

        keys = pygame.key.get_pressed() #get the keys that are pressed
        if keys[pygame.K_a] and player.x - PLAYER_VEL >= 0:
            player.x -= PLAYER_VEL

        if keys[pygame.K_d] and player.x + PLAYER_VEL + player.width <= WIDTH:  #check if the player rectangle is within the window player starts at 0,0 
                                                                                #so we need to add the width of the player to the x coordinate
            player.x += PLAYER_VEL

        for star in stars[:]: #create a copy of the list so that we can remove items from the original list if offscreen or hit player
            star.y += STAR_VEL
            if star.y > HEIGHT:
                stars.remove(star)
            elif star.y + star.height >= player.y and star.colliderect(player):
                stars.remove(star)
                hit = True
                break
        
        if hit:
            lost_text = FONT.render("You Lost!", 1, "white")
            WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2)) #draw the text at the center of the screen
            pygame.display.update() #update with text                                                      #divide text width and heighth by 2 to get the center
            pygame.time.delay(4000)
            break

        draw(player, elapsed_time, stars)

    pygame.quit()

#check if the file is ran directly
if __name__ == "__main__":
    main()