#Below code was taken from this open source project: https://github.com/bamboocalc/continuous-text-sounds
# MIT License
#
# Copyright (c) 2024 Chris
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.


init python:
    import random
##############################################################################
# This function is optional. Only include it if you want automatic pauses between punctuation
#    def typography(what):
#        replacements = [
#                ('. ','. {w=.2}'), # Moderate pause after periods
#                ('? ','? {w=.25}'), # Long pause after question marks
#                ('! ','! {w=.25}'), # Long pause after exclamation marks
#                (', ',', {w=.15}'), # Short pause after commas
#        ]
#        for item in replacements:
#           what = what.replace(item[0],item[1])
#        return what
#    config.say_menu_text_filter = typography # This ensures the text block has the same ID value, even after all the replacements are made
##############################################################################

##############################################################################
    # This function makes the continuous text sounds
    def text_sounds(event, interact=False, name=None, audio_file_count=1,  **kwargs):
        
        if event == "show":  # When textbox is shown
            what = renpy.store._last_say_what # This grabs the text that was most recently spoken on-screen
            if what:
                sound_count = len(what)
            else:
                sound_count = 5

            for _ in range(sound_count): # This creates a sound queue based on how many characters are in the dialogue block
                randosound = renpy.random.randint(1, audio_file_count) # This generates a random number between 1 and 11 inclusive. Change this based on how many sound files you have
                renpy.sound.queue(f"audio/mumble/{name}{randosound}.wav", channel="sound", loop=False)

        elif event == "end" or event == "slow_done":
            renpy.sound.stop(channel="sound") # This stops the text sounds if there is a pause in the dialogue or the text has finished displaying

            randosound = renpy.random.randint(1, audio_file_count) # This generates a random number between 1 and 11 inclusive. Change this based on how many sound files you have
            #renpy.sound.play(f"audio/mumble/{name}{randosound}.wav", channel="sound", loop=False) # This plays one final uninterrupted sound at the end of the dialogue block
##############################################################################
