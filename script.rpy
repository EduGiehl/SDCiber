# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")

#default fase = None

# The game starts here.

label start:

    #label desktop_loop:
    call screen desktop
        #jump desktop_loop
            
    pause

    # These display lines of dialogue.

    e "You've created a new Ren'Py game."

    return
