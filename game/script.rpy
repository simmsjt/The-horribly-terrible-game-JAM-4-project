# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
define a = Character("Alien", color="#c8c8ff", callback=text_sounds)
#define n = nvl_narrator
define an = Character("Alien", kind=nvl, color="#c8c8ff",callback=text_sounds)

# The game starts here.
label start:

    $ print ("Starting the game...")
    # Show a background.
    scene bg notebook
    
    # This shows a character sprite.
    show alien neutral
    # These display lines of dialogue.

    a "Hello human."
    a "This is a test...only a test..."
    a "return to your work human..."
    an "This is a test of nvl"

    an "This is a test of nvl"

    return
