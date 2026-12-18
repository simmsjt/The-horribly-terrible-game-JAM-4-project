# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define a = Character("Alien")


# The game starts here.

label start:


    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to thez
    # images directory to show it.

    scene bg notebook

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show alien neutral

    # These display lines of dialogue.

    a "Hello human."

    a "This is a test...only a test..."

    a "return to your work human..."

    # This ends the game.

    return
