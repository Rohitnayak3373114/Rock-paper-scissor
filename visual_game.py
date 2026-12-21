import pygame
import random

pygame.init()

screen = pygame.display.set_mode((900,600))

pygame.display.set_caption("Rock Paper Scissors")
font = pygame.font.Font(None,60)
button_font = pygame.font.Font(None,40)

rock_button = pygame.Rect(100,250,200,80)
paper_button = pygame.Rect(350,250,200,80)
scissors_button = pygame.Rect(600,250,200,80)
reset_button = pygame.Rect(640,540,200,60)

player_choice=""
computer_choice=""
result = ""
player_score=0
computer_score=0
draws = 0
round_number = 0
game_status="Choose your move!"

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
               
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if rock_button.collidepoint(event.pos):
               player_choice = "Rock"

            elif paper_button.collidepoint(event.pos):
                player_choice = "Paper"   

            elif scissors_button.collidepoint(event.pos):
                player_choice = "Scissors"

            elif reset_button.collidepoint(event.pos):
                player_score=0
                computer_score=0
                draws=0
                player_choice=""
                computer_choice=""
                result=""
                game_status="Choose your move!"
                continue

        else:
            continue   
        if player_choice !="":
            computer_choice= random.choice(["Rock","Paper","Scissors"])
            round_number +=1
        
            if player_choice == computer_choice:
                result="It's a Draw!"
                draws +=1
                game_status="Round completed!"
            elif player_choice == "Rock" and computer_choice == "Scissors":
                result = "You Win!"
                player_score +=1
                game_status="Round completed!"

            elif player_choice == "Paper" and computer_choice == "Rock":
                result = "You Win!"
                player_score +=1
                game_status="Round completed!"

            elif player_choice == "Scissors" and computer_choice == "Paper":
                result = "You Win!"
                player_score +=1
                game_status="Round completed!"

            else:
                result = "Computer Wins!"
                computer_score +=1
                game_status="Round completed!"

            

    screen.fill((30,30,50))
    title = font.render("ROCK PAPER SCISSORS",True,(225,255,255))
    screen.blit(title,(230,50))

    mouse_pos= pygame.mouse.get_pos()
    if rock_button.collidepoint(mouse_pos):
        rock_color=(80,180,240)
    else:
        rock_color=(50,150,220)
    if paper_button.collidepoint(mouse_pos):
        paper_color=(80,220,150)
    else:
        paper_color=(50,180,120)
    if scissors_button.collidepoint(mouse_pos):
        scissors_color=(250,120,120)
    else:
        scissors_color=(220,80,80)
    
    

   
    pygame.draw.rect(screen,rock_color,rock_button,border_radius=12)
    pygame.draw.rect(screen, paper_color, paper_button, border_radius=12)
    pygame.draw.rect(screen, scissors_color, scissors_button, border_radius=12)
    pygame.draw.rect(screen,(100,70,70),reset_button,border_radius=12)


    rock_text = button_font.render("ROCK", True, (255, 255, 255))
    paper_text = button_font.render("PAPER", True, (255, 255, 255))
    scissors_text = button_font.render("SCISSORS", True, (255, 255, 255))
    reset_text = button_font.render("RESET",True,(255,255,255))


    choice_text = button_font.render(
        "your choice:  "+ player_choice,True, (225,255,255)
    )

    computer_text = button_font.render(
        "Computer:" + computer_choice,True,(255,255,255)
    )
    result_text = button_font.render(result,True,(225,225,0))
    score_text = button_font.render(
       f"Player:{player_score} Computer:{computer_score} Draws:{draws}",
       True,
       (225,255,255)
    )
    round_text=button_font.render(
        "Round:"+ str(round_number),True,(255,255,255)
    )
    status_text=button_font.render(
        game_status,True,(200,200,200)
    )

    screen.blit(rock_text,(155,275))
    screen.blit(paper_text, (395, 275))
    screen.blit(scissors_text, (620, 275))
    screen.blit(choice_text,(300,400))
    screen.blit(computer_text,(300,450))
    screen.blit(result_text,(350,520))
    screen.blit(score_text,(150,570))
    screen.blit(reset_text,(685,555))
    screen.blit(round_text,(700,100))
    screen.blit(status_text,(350,120))

    pygame.display.update()

pygame.quit()