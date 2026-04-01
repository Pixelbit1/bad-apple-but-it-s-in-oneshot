from PIL import Image
import pygame
import time
import os
import sys
import random

#get the image
current_frame = Image.open(os.path.join(sys.path[0], "frames/badAppleFrame00108045.png"), "r")

#this is what the grid looks like right now
current_grid = []

#this grid shows our desired grid state
goal_grid = []

#this grid compares our desired grid to our current one and marks each different tile as "1"
parity_grid = []

#initialize ALL the grids to have 1 values everywhere
for i in range(12):
    temp_array = []
    for i in range(11):
        temp_array.append(1)
    current_grid.append(temp_array)
    goal_grid.append(temp_array)
    parity_grid.append(temp_array)


#changes depending on what part of the video we're on
def checkBackgroundColor(frame_number):
    if (frame_number <= 8443) or (8821 <= frame_number <= 9262) or (11320 <= frame_number <= 11613) or (11640 <= frame_number <= 11665) or (11826 <= frame_number <= 12240) or (12648 <= frame_number <= 13409):
        return "white"
    
    elif (8444 <= frame_number <= 8820) or (9263 <= frame_number <= 10340) or (10506 <= frame_number <= 11319) or (11614 <= frame_number <= 11639) or (11666 <= frame_number <= 11740) or (12225 <= frame_number <= 12647) or (13410 <= frame_number <= 14115):
        return "black"

    elif (11741 <= frame_number <= 11825):
        return "reisen" #it looks bad unless i do this

    else:
        return "gray" #or "grey." idk bro

#these are for knowing which frame we're on
current_number = 8045 #idk why davinci resolve made it start at 8045
#^ change this if you stop the program midway through and want to resume from there. just make sure you grid state starts at all black
current_number_string = str(current_number)

#check every pixel in the frame, then append it to the goal_grid variable
def updateGrid(grid_to_update):
    
    row_value = 0
    
    while row_value < 12:
        temp_array = []
        column_value = 0
        
        while column_value < 11:
            
            if checkBackgroundColor(current_number) == "white":
                if sum(current_frame.getpixel([column_value, row_value])) < 380:
                    temp_array.append(1)
                else:
                    temp_array.append(0)

            elif checkBackgroundColor(current_number) == "black":
                if sum(current_frame.getpixel([column_value, row_value])) < 200:
                    temp_array.append(1)
                else:
                    temp_array.append(0)

            elif checkBackgroundColor(current_number) == "gray":
                if sum(current_frame.getpixel([column_value, row_value])) < 450:
                    temp_array.append(1)
                else:
                    temp_array.append(0)

            elif checkBackgroundColor(current_number) == "reisen":
                if sum(current_frame.getpixel([column_value, row_value])) < 100:
                    temp_array.append(1)
                else:
                    temp_array.append(0)

            column_value += 1

        grid_to_update[row_value] = temp_array
        row_value += 1


#compare each pixel between the two grids and mark each different tile
def updateParityGrid():
    
    row_value = 0

    while row_value < 12:
        temp_array = []
        column_value = 0

        while column_value < 11:

            thing_modulated =  ((current_grid[row_value][column_value] + goal_grid[row_value][column_value]) % 2)
            temp_array.append(thing_modulated)
            column_value += 1

        parity_grid[row_value] = temp_array
        row_value += 1
            

updateGrid(goal_grid)
updateParityGrid()



#basic controller stuff
from pynput.keyboard import Key, Controller
import time

keyboard = Controller()

hold_time = 0.05
buffer_time = 0.125

def moveRight(amount):
    for i in range(amount):
        keyboard.press(Key.right)
        time.sleep(hold_time)
        keyboard.release(Key.right)
        time.sleep(buffer_time)

def moveLeft(amount):
    for i in range(amount):
        keyboard.press(Key.left)
        time.sleep(hold_time)
        keyboard.release(Key.left)
        time.sleep(buffer_time)

def moveDown(amount):
    for i in range(amount):
        keyboard.press(Key.down)
        time.sleep(hold_time)
        keyboard.release(Key.down)
        time.sleep(buffer_time)

def moveUp(amount):
    for i in range(amount):
        keyboard.press(Key.up)
        time.sleep(hold_time)
        keyboard.release(Key.up)
        time.sleep(buffer_time)

def screenshot():
    keyboard.press(Key.f12)
    time.sleep(hold_time)
    keyboard.release(Key.f12)
    time.sleep(buffer_time)


#This has to be defined outside functions, since it doesn't remain constant
current_side = "left"

def checkWhichFiveMethodIsFaster(row_to_check):
    
    #in case you wanted to check how long it takes using the start method
    """
    if current_side == "left":
        current_index = 0
    elif current_side == "right":
        current_index = 10
    start_method_steps = 0
    for i in range(11):
        if parity_grid[row_to_check][current_index] == 1:
            
            if current_side == "left":
                start_method_steps += ((current_index + 1) * 2)
            elif current_side == "right":
                start_method_steps += ((10 - current_index + 1) * 2)
        
        if current_side == "left":
            current_index += 1
        elif current_side == "right":
            current_index -= 1
    """

    if current_side == "left":
        current_index = 0
    elif current_side == "right":
        current_index = 10
    tile_count = 0
    first_tile_index = 0
    third_tile_index = 0
    three_method_steps = 0
    five_method_steps = 0
    for i in range(11):

        if parity_grid[row_to_check][current_index] == 1:
            tile_count +=1

            #The five method code
            if tile_count == 1:
                first_tile_index = current_index
                if current_side == "left":
                    five_method_steps += ((current_index + 1) * 2)
                elif current_side == "right":
                    five_method_steps += ((10 - current_index + 1) * 2)
            if tile_count > 1:
                five_method_steps += abs((current_index - first_tile_index) * 2)

            #The three method code
            if tile_count <= 3:
                if current_side == "left":
                    three_method_steps += ((current_index + 1) * 2)
                elif current_side == "right":
                    three_method_steps += ((10 - current_index + 1) * 2)
            if tile_count == 3:
                third_tile_index = current_index 
            if tile_count > 3:
                three_method_steps += abs((current_index - third_tile_index) * 2)

        if current_side == "left":
            current_index += 1
        elif current_side == "right":
            current_index -= 1


    if three_method_steps < five_method_steps:
        return "three_method"
    else:
        return "five_method"

def leftCrossing(row_index):
    column_index = 0

    #2 or less
    if sum(parity_grid[row_index][:6]) >= 4:
        while column_index < 6:
            if parity_grid[row_index][column_index] == 0:
                moveRight(column_index + 1)
                moveLeft(column_index + 1)
            column_index += 1

    #3 exactly
    if sum(parity_grid[row_index][:6]) == 3:
        first_tile_index = 0
        tile_count = 0
        while column_index < 6:
            if parity_grid[row_index][column_index] == 0:
                tile_count += 1
                if tile_count == 1:
                    first_tile_index = column_index
                    moveRight(column_index + 1)
                elif tile_count == 2:
                    moveRight(column_index - first_tile_index)
                    moveLeft(column_index - first_tile_index)
                elif tile_count == 3:
                    moveRight(column_index - first_tile_index)
                    moveLeft(column_index + 1)
            column_index += 1

    #4 exactly
    if sum(parity_grid[row_index][:6]) == 2:
        second_tile_index = 0
        tile_count = 0
        while column_index < 6:
            if parity_grid[row_index][column_index] == 0:
                tile_count += 1
                if tile_count == 1:
                    moveRight(column_index + 1)
                    moveLeft(column_index + 1)
                elif tile_count == 2:
                    second_tile_index = column_index
                    moveRight(column_index + 1)
                elif tile_count == 3:
                    moveRight(column_index - second_tile_index)
                    moveLeft(column_index - second_tile_index)
                elif tile_count == 4:
                    moveRight(column_index - second_tile_index)
                    moveLeft(column_index + 1)
            column_index += 1

    #5 exactly
    if sum(parity_grid[row_index][:6]) == 1:
        first_tile_index = 0
        tile_count = 0
        while column_index < 6:
            if parity_grid[row_index][column_index] == 0:
                tile_count += 1
                if tile_count == 1:
                    first_tile_index = column_index
                    moveRight(column_index + 1)
                elif tile_count <= 4 and tile_count > 1:
                    moveRight(column_index - first_tile_index)
                    moveLeft(column_index - first_tile_index)
                elif tile_count == 5:
                    moveRight(column_index - first_tile_index)
                    moveLeft(column_index + 1)
            column_index += 1

def rightCrossing(row_index):
    column_index = 10

    #2 or less
    if sum(parity_grid[row_index][-5:]) >= 3:
        while column_index >= 6:
            if parity_grid[row_index][column_index] == 0:
                moveLeft(10 - column_index + 1)
                moveRight(10 - column_index + 1)
            column_index -= 1

    #3 exactly
    if sum(parity_grid[row_index][-5:]) == 2:
        first_tile_index = 0
        tile_count = 0
        while column_index >= 6:
            if parity_grid[row_index][column_index] == 0:
                tile_count += 1
                if tile_count == 1:
                    first_tile_index = column_index
                    moveLeft(10 - column_index + 1)
                elif tile_count == 2:
                    moveLeft(first_tile_index - column_index)
                    moveRight(first_tile_index - column_index)
                elif tile_count == 3:
                    moveLeft(first_tile_index - column_index)
                    moveRight(10 - column_index + 1)
            column_index -= 1

    #4 exactly
    if sum(parity_grid[row_index][-5:]) == 1:
        second_tile_index = 0
        tile_count = 0
        while column_index >= 6:
            if parity_grid[row_index][column_index] == 0:
                tile_count += 1
                if tile_count == 1:
                    moveLeft(10 - column_index + 1)
                    moveRight(10 - column_index + 1)
                elif tile_count == 2:
                    second_tile_index = column_index
                    moveLeft(10 - column_index + 1)
                elif tile_count == 3:
                    moveLeft(second_tile_index - column_index)
                    moveRight(second_tile_index - column_index)
                elif tile_count == 4:
                    moveLeft(second_tile_index - column_index)
                    moveRight(10 - column_index + 1)
            column_index -= 1

    #5 exactly
    if sum(parity_grid[row_index][-5:]) == 0:
        first_tile_index = 0
        tile_count = 0
        while column_index >= 6:
            if parity_grid[row_index][column_index] == 0:
                tile_count += 1
                if tile_count == 1:
                    first_tile_index = column_index
                    moveLeft(10 - column_index + 1)
                elif tile_count <= 4 and tile_count > 1:
                    moveLeft(first_tile_index - column_index)
                    moveRight(first_tile_index - column_index)
                elif tile_count == 5:
                    moveLeft(first_tile_index - column_index)
                    moveRight(10 - column_index + 1)
            column_index -= 1


#the EVIL algorithm
def nikoMove():
    global current_side
    if total_new_pixels == 0:
        if random.randint(1, 2) == 1:
            moveUp(1)
            moveDown(1)
        time.sleep(0.1)
        screenshot()
        return

    row_index = 0

    while row_index < 12:
        
        if current_side == "left":
            column_index = 0
        elif current_side == "right":
            column_index = 10

        if sum(parity_grid[row_index]) <= 2:
            for i in range(11):
                if parity_grid[row_index][column_index] == 1:
                    if current_side == "left":
                        moveRight(column_index + 1)
                        moveLeft(column_index + 1)
                    elif current_side == "right":
                        moveLeft(10 - column_index + 1)
                        moveRight(10 - column_index + 1)

                if current_side == "left":
                    column_index += 1
                elif current_side == "right":
                    column_index -= 1

        
        if sum(parity_grid[row_index]) == 3:
            first_tile_index = 0
            tile_count = 0
            
            for i in range(11):
                if parity_grid[row_index][column_index] == 1:
                    tile_count += 1
                    
                    if tile_count == 1:
                        first_tile_index = column_index
                        if current_side == "left":
                            moveRight(column_index + 1)
                        elif current_side == "right":
                            moveLeft(10 - column_index + 1)
                    elif tile_count == 2:
                        if current_side == "left":
                            moveRight(column_index - first_tile_index)
                            moveLeft(column_index - first_tile_index)
                        elif current_side == "right":
                            moveLeft(first_tile_index - column_index)
                            moveRight(first_tile_index - column_index)
                    elif tile_count == 3:
                        if current_side == "left":
                            moveRight(column_index - first_tile_index)
                            moveLeft(column_index + 1)
                        elif current_side == "right":
                            moveLeft(first_tile_index - column_index)
                            moveRight(10 - column_index + 1)

                if current_side == "left":
                    column_index += 1
                elif current_side == "right":
                    column_index -= 1
                


        if sum(parity_grid[row_index]) == 4:
            #GO MY COPY PASTING POWERS!!!
            second_tile_index = 0
            tile_count = 0
            
            for i in range(11):
                if parity_grid[row_index][column_index] == 1:
                    tile_count += 1
                    

                    if tile_count == 1:
                        if current_side == "left":
                            moveRight(column_index + 1)
                            moveLeft(column_index + 1)
                        elif current_side == "right":
                            moveLeft(10 - column_index + 1)
                            moveRight(10 - column_index + 1)
                    elif tile_count == 2:
                        second_tile_index = column_index
                        if current_side == "left":
                            moveRight(column_index + 1)
                        elif current_side == "right":
                            moveLeft(10 - column_index + 1)
                    elif tile_count == 3:
                        if current_side == "left":
                            moveRight(column_index - second_tile_index)
                            moveLeft(column_index - second_tile_index)
                        elif current_side == "right":
                            moveLeft(second_tile_index - column_index)
                            moveRight(second_tile_index - column_index)
                    elif tile_count == 4:
                        if current_side == "left":
                            moveRight(column_index - second_tile_index)
                            moveLeft(column_index + 1)
                        elif current_side == "right":
                            moveLeft(second_tile_index - column_index)
                            moveRight(10 - column_index + 1)

                if current_side == "left":
                    column_index += 1
                elif current_side == "right":
                    column_index -= 1


        if sum(parity_grid[row_index]) == 5:
            faster_method = checkWhichFiveMethodIsFaster(row_index)
            tile_count = 0

            if faster_method == "three_method":
                #copy paste part 2
                #i probably should've just made these functions but EH. IF IT WORKS IT WORKS
                third_tile_index = 0

                for i in range(11):
                    if parity_grid[row_index][column_index] == 1:
                        tile_count += 1
                        

                        if tile_count <= 2:
                            if current_side == "left":
                                moveRight(column_index + 1)
                                moveLeft(column_index + 1)
                            elif current_side == "right":
                                moveLeft(10 - column_index + 1)
                                moveRight(10 - column_index + 1)
                        elif tile_count == 3:
                            third_tile_index = column_index
                            if current_side == "left":
                                moveRight(column_index + 1)
                            elif current_side == "right":
                                moveLeft(10 - column_index + 1)
                        elif tile_count == 4:
                            if current_side == "left":
                                moveRight(column_index - third_tile_index)
                                moveLeft(column_index - third_tile_index)
                            elif current_side == "right":
                                moveLeft(third_tile_index - column_index)
                                moveRight(third_tile_index - column_index)
                        elif tile_count == 5:
                            if current_side == "left":
                                moveRight(column_index - third_tile_index)
                                moveLeft(column_index + 1)
                            elif current_side == "right":
                                moveLeft(third_tile_index - column_index)
                                moveRight(10 - column_index + 1)

                    if current_side == "left":
                        column_index += 1
                    elif current_side == "right":
                        column_index -= 1



            elif faster_method == "five_method":
                first_tile_index = 0

                for i in range(11):
                    if parity_grid[row_index][column_index] == 1:
                        tile_count += 1

                        if tile_count == 1:
                            first_tile_index = column_index
                            if current_side == "left":
                                moveRight(column_index + 1)
                            elif current_side == "right":
                                moveLeft(10 - column_index + 1)
                            
                        elif tile_count <= 4 and tile_count > 1:
                            if current_side == "left":
                                moveRight(column_index - first_tile_index)
                                moveLeft(column_index - first_tile_index)
                            elif current_side == "right":
                                moveLeft(first_tile_index - column_index)
                                moveRight(first_tile_index - column_index)
                        
                        elif tile_count == 5:
                            if current_side == "left":
                                moveRight(column_index - first_tile_index)
                                moveLeft(column_index + 1)
                            elif current_side == "right":
                                moveLeft(first_tile_index - column_index)
                                moveRight(10 - column_index + 1)
                    
                    if current_side == "left":
                        column_index += 1
                    elif current_side == "right":
                        column_index -= 1


        #the dark and sinister "cross the board" algorithm
        #oh wow i REALLY should have made the tile algorithms separate functions so i could call them here. oops. too late.
        if sum(parity_grid[row_index]) >= 6:
            
            #Remember, we need to toggle nearby tiles that DON'T want to be toggled
            #That way, when we cross it, they'll be toggled back

            if current_side == "left":
                leftCrossing(row_index)
                moveRight(12)
                rightCrossing(row_index)
                current_side = "right"
            elif current_side == "right":
                rightCrossing(row_index)
                moveLeft(12)
                leftCrossing(row_index)
                current_side = "left"

                

        row_index += 1
        moveDown(1)

    #screenshots on a random step
    randomScreenshot = random.randint(0,11)
    for i in range(12):
        moveUp(1)
        if i == randomScreenshot:
            screenshot()





screen = pygame.display.set_mode((220, 240))


#gotta initialize this out here so it works on the first run in the loop
the_path = str ("frames/badAppleFrame00108045.png")

running = True

image_for_pygame = pygame.image.load(os.path.join(sys.path[0], the_path), "r")
icon_for_pygame = pygame.image.load(os.path.join(sys.path[0], str("touhou-wiki.png")), "r")
image_for_pygame = pygame.transform.scale(image_for_pygame, (220, 240))
screen.blit(image_for_pygame, (0, 0))
pygame.display.set_caption("bad apple")
pygame.display.set_icon(icon_for_pygame)
pygame.display.flip()

print("Grace period to setup...")
time.sleep(5)

print("Grace period ended!")

while running:

    #get the current frame, before it changes
    updateGrid(current_grid)

    #actually getting the current frame, which requires some doohickery because of file names and corrupted files
    corruption_check = True
    while corruption_check:
        current_number += 1
        current_number_string = str(current_number)
        while len(current_number_string) < 5:
            current_number_string = "0" + current_number_string
        the_path = str ("frames/badAppleFrame001" + current_number_string + ".png")

        try:
            current_frame = Image.open(os.path.join(sys.path[0], the_path), "r")
            image_for_pygame = pygame.image.load(os.path.join(sys.path[0], the_path), "r")
            image_for_pygame = pygame.transform.scale(image_for_pygame, (220, 240))
            corruption_check = False
        except:
            print("Animation is finished! Closing program")
            exit()


    updateGrid(goal_grid)
    updateParityGrid()


    #showing the current frame on the pygame window, upscaled
    screen.blit(image_for_pygame, (0, 0))
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    total_new_pixels = 0
    for i in parity_grid:
        total_new_pixels += sum(i)



    print("Current file: " + the_path)
    print("New pixels: " + str(total_new_pixels))
    for i in goal_grid:
        print(i)

    #there's so freaking much packed into this function
    nikoMove()

    #buffer time, for safety
    time.sleep(0.04)