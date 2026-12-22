# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
#define alien = Character("Alien", color="#c8c8ff", callback=text_sounds)
#define ezn = Character("Eliza", kind=nvl, color="#c8c8ff",cb_name="Eliza",callback=text_sounds)
define n = Character(None, kind=nvl)
define ez = Character("Eliza", color="#c8c8ff",cb_name="Eliza", cb_audio_file_count=2, callback=text_sounds)
define em = Character("Emma", color="#c8c8ff",cb_name="Emma",cb_audio_file_count=2, callback=text_sounds)
define ax = Character("Alex", color="#c8c8ff",cb_name="Alex", callback=text_sounds)
define alexinternal = Character(None, color="#c8c8ff",kind=nvl,cb_name="Alex")
define d = Character("Doug", color="#c8c8ff",cb_name="Doug",callback=text_sounds)
define cl = Character("Classmate", color="#c8c8ff",  what_italic=True)

#Eliza Sprites
image eliza smug silent = "eliza/elizasmugsilent.png"
image eliza smug talking = "eliza/elizasmugtalking.png"
image eliza neutral = "eliza/elizaneutral.png"
image eliza happy = "eliza/elizahappy.png"
image eliza confused = "eliza/elizaconfused.png"
#new ones
image eliza blush = "eliza/elizablush.png"
image eliza blushing mouth closed = "eliza/elizablushingmouthclosed.png"
image eliza blushing mouthopen = "eliza/elizablushingmouthopen.png" #made mouthopen one word cuz it was triggering some kind of syntax 
image eliza flushed = "eliza/elizaflushed.png"
image eliza nefarious = "eliza/elizanefarious.png"
image eliza pensive = "eliza/elizapensive.png"
image eliza tears = "eliza/elizatears.png"
image eliza confused2 = "eliza/elizaconfused2.png"
image eliza pensive2 = "eliza/elizamorepensive.png"

#Emma Sprites
image emma happy = "emma/emmahappy.png"
image emma confused = "emma/emmaconfused.png"
image emma confused more = "emma/emmaconfusedmore.png"
image emma stareyed = "emma/emmastareyed.png"
image emma tongue = "emma/emmatongueout.png"
image emma armsout = "emma/emmaarmsout.png"
image emma sad = "emma/emmasad.png"
image emma crying = "emma/emmacrying.png"
#new ones
image emma idk = "emma/emmaidkwhatucallthisone.png"
image emma pursed = "/emma/emmapursedlips.png"
image emma browraise = "emma/emmabrowraise.png"
image emma colonthree = "emma/emmacolonthree.png"
image emma colonthree blush = "emma/emmacolonthreeblush.png"
image emma arms together = "emma/emmahandsclasped.png"
image emma browraise2 = "emma/emmabrowraise2.png"
image emma crazy = "emma/emmacrazy.png"

#Alex Sprites
image alex neutral = "alex/alexneutral.png"
image alex arrested = "alex/alexarrested.png"
image alex love = "alex/alexlove.png"
image alex blushing = "alex/alexblushing.png"
image alex tongue = "alex/alextongueout.png"
#new ones
image alex arms up = "alex/alexarmsup.png"
image alex indignant = "alex/alexindignant.png"
image alex mouthopen = "alex/alexmouthopen.png"
image alex neutral blush = "alex/alexneutralblush.png"

#Other Sprites
#image doug = Placeholder("Doug")
#image alien = "alien.png"

#the backgrounds are technically overlays, but they are used as backgrounds so i put them here
image overlay classroom = "bg/classroom.png"
image overlay cafeteria = "bg/cafeteria.png"
image overlay hallway = "bg/hallway.png"
image overlay jailcell = "bg/jailcell.png"
image overlay elizaaurafarming = "bg/elizaaurafarming.png"
image overlay elizatable = "bg/table.png"
image overlay emptyclassroom = "bg/emptyclassroom.png"

# ending cgs
image cg ending1 = "cg/methlord.png"
image cg ending2 = "cg/zodiac.png"
image cg ending3 = "cg/true.png"

#flags
default persistent.ending_one_reached = False
default persistent.ending_two_reached = False
default persistent.ending_three_reached = False

#sfx
#FX silly girls.wav by v0idation -- https://freesound.org/s/220149/ -- License: Creative Commons 0




define config.nvl_paged_rollback = True

define fast_out_left = MoveTransition(0.2, leave=offscreenleft)

default preferences.volume.sfx = 0.6

# The game starts here.
label start:
    scene bg notebook
    show overlay hallway

    menu:
            "route 1":
                jump cheat
            "route 2":
                jump confessed_to_katie
            "route 3":
                jump route_3
            "intro":
                pass

    n "greetings. my name is Eliza"
    
    show eliza happy at center with dissolve

    n "i have never had a friend, and i never plan to"

    n "every \"conversation\" i have ever had exists as a Permanent stain on my very being."

    n "sometimes i wonder if the reason no one talks to me is not infact due to me being a Stone Fucking cold lone wolf but because others can see underneath, into the core rottenness of my soul and internal mind palace"

    n "but every single time, i rest assured that this is not the case. it would be impossible, as i am a Master Manipulator"

    nvl clear

    n "exhibit a \"Emma\""

    nvl clear

    show eliza smug silent at left with move

    show emma happy at right with dissolve

    n "the connection me and the \"emma\" human share may appear to bumbling baffoons such as her and any outside observers as something resembling the social cancer known as \"friendship,\" but this is just one out of many simple ruses in my arsenal"

    n "you see, unbenownst to her or to anyone else, to me she is something much More than a friend, she is my \"Mental Subject.\" in other words, my pawn"

    n "it all started with on a mere whim. i, for whatever godforsaken reason, probably pity, decided to help her out with some homework"

    n "this decision would eventually prove to have a much higher Return On Investment than initially anticipated, as one day, completely unprompted, she just came up to me and helped with mine. free of charge. and i thought to myself, \"wow, is this girl a sucker or what?\""

    n "so i got curious and decided to help her again, to see if she'd fall for it a second time. lo and behold, she did"

    nvl clear

    hide emma
    hide eliza
    with dissolve

    show eliza nefarious at center with dissolve

    n "with each and every ring of pavlovs bell, she ran with her tail wagging right up to her food bowl with the biggest, stupidest grin on her face, somehow completely oblivious to the fact that i was just taking her for a ride"

    n "and as this went on, she seemed to have developed some sort of odd affinity for me. i couldnt explain it myself, but thats just how things played out"

    n "fine by me, because shes friends with the entire grade and could therefore Ruin anyone she so desires with a snap of her finger. which i could now basically also do by extention"

    n "thats how i ended up in a friendship-adjacent situation, despite my best efforts"

    n "but enough about that, as far more important things are at hand"

    nvl clear
    
    show eliza happy

    n "today is the day the midterm results come in, and the fruits of my labor are finally within my grasp"

    n "because i came in first"

    n "i don't even need to look at the board"

    n "i could just close my eyes"

    n "infact, i think i will do just that. because i am just so sure of myself and would never be Afraid to look at outcomes i possess 100\% steel reinforced confidence in or anything like that"

    nvl clear

    show eliza smug silent 

    n "thats it!"

    n "i can see it so clearly, inside my own mind"

    n "its so beautiful!"

    n "and whats that? i think i hear something?"

    n "is that Mr Big Hotshot alex booted off his throne and crying to me for forgiveness?"

    show eliza smug silent at left with move

    show emma confused at right with easeinright

    em "Ummm, what are you doing? o_0"

    show eliza smug talking

    nvl clear

    #show eliza smug talking with dissolve

    ez "basking in my Glory... Do you mind?"

    show emma happy

    em "Your glory? Whaddaya mean? :p"

    show eliza neutral

    ez "what do you think"
    
    show emma confused more at right

    em "OHH YEAHHHHH!! The midterms!" 
    
    show emma stareyed

    em "Wait... OMG!!!! YOU DID GREAT!!?"

    ez "yes, im well aware. now may i savor my victory in peace?"

    em "YOU GOT SECOND PLACE!!!!"

    show eliza confused

    ez ""

    ez "what"

    hide eliza
    hide emma
    with dissolve

    n "how..."
    n "all my hard work..."
    n "and number one is..."
    n "no....." 
    n "nononononono"
    n "anyone but-"

    show alex neutral at center with dissolve
    hide alex neutral at center with dissolve

    show emma stareyed at right
    show eliza confused at left
    with dissolve
    nvl clear
    em "LIZA LIZA LIZAAAAA OMG OMG OMGGG!!!"

    ez "   "

    em "LOOKLOOKLOOK LOOK AT HIM DO U SEE HIM????"
    nvl clear

    hide emma
    hide eliza
    with dissolve

    n "yes."

    n "yes. i do."

    show alex neutral at center with dissolve

    n "enter alex. a regrettable specimen only put on this earth in what was likely a conspiracy to push my already tortured psyche to its breaking point"

    n "everything about him Pisses me the Fuck off"

    n "his hair, his glasses, his face, his glasses"

    n "he thinks he's hot shit, the \"bees knees,\" if you will"

    nvl clear

    n "even just the look on his face. you dont even need to hear him speak, infact, im not sure i ever have" 
    
    n "you can just tell he thinks hes on another level than everyone else around him, a nuerosis clearly formed in an effort to compensate for dehabilitating feelings of inferiority and insecurity"

    n "a textbook case of projection"

    nvl clear

    n "he may have gotten one up on me again, through what i can only assume was sheer luck and also spite, but after this stunt, i can assure you hes not long for life"

    n "i have a secret Emma Shaped weapon"

    n "you may think, \"wont her pathetic little crush on him throw a wrench in that plan?\""

    n "but feelings of love can easily turn to feelings of hate in equal measure. a switch trivial to flip for a puppetmaster such as myself"

    nvl clear

 

    n "i will spin a fiction about him so damning and so controversial, that his reputation will be six feet under, and emma will never forgive him"

    n "and as we all know, hell hath no fury like a woman scorned"

    n "he will never get hired by any job ever, no woman will ever speak to him again, his life will be completely over. he will be out on the street, selling sardines from a cup for the rest of his life, and i will gleefully count the days until i get to join the groups of passerbys waiting in line to spit on him"
    
    hide alex
label firstchoice:  
    show eliza happy at left 
    show emma confused at right
    with dissolve

    ez "oh yeah. howd it slip my mind? did you hear he-"

    nvl clear

    menu:
        "was actually cheating on the test?":
            jump cheat
        "confessed to katie?":
            jump confessed_to_katie
    
label cheat:
    show eliza smug silent at left

    show emma browraise at right with dissolve
    
    em "Huh?? But he's been studying in school 24/7?"

    ez "that was cheat preparation. he was preparing to cheat. right under our Noses"

    show emma more confused at right with dissolve

    em "WHAAAA? Is that really true??"

    show eliza smug talking at left with dissolve

    ez "yes. do not be fooled by appearances. lest you fall victim to evil conniving manipulators. like for example him"

    em "Hmmm..."

    em "I guess I'll have to chew on that hahaha!! I gotta dip for now though, sorry! Great job by the way! Never doubted you for a second!!"

    show eliza happy

    ez "farewell"

    hide emma with easeoutright

    n "hook line and sinker. it really is too easy for someone like me. i almost feel bad for him, or atleast i would if he didn't start it. or atleast i would if i was capable of feeling remorse also. after lying through my teeth and eviscerating the prospects of 2 potential lovers, i exit the scene feeling Nothing. because feelings arent exactly something i do"

    n "and on my way out, i just cant help but overhear an exchange of words i happen to find most intriguing"

    nvl clear

    cl "Yeah, It's not really much of a surprise considering it's him. But, well... You didn't hear it from me. But someone told me he was actually cheating!" #make this italics

    n "first of all it is definitely a surprise thats the sort of thing you would say if it was someone intelligent and not a moron like oh i dont know Me second of all checkmate"

    n "it really is just too damn easy"

    hide eliza with dissolve

    nvl clear

    #end scene

    #a bit later

    #eliza is sitting alone at the lunch table

    show overlay cafeteria with fade

    show eliza smug silent at center with dissolve

    n "ah, the cafeteria. the classic location for Reconnaissance. that is, for those that still have some sense left in them"

    n "sitting alone at lunch everyday minus the occasional visit from emma might seem \"really sad\" and like im some sort of \"friendless loser\" as some have said. in all actuality, i am actually much closer to a \"really not sad friendless winner.\" because being by myself means being by the de facto smartest Bitch in the school, no holds barred. and thats a very, very powerful ally to have"

    n "one perk of this arrangement is that i get to easily listen in on other peoples conversations. so i am basically a spy. which maybe i should put on my resume incase my current career path in LSSGMS (Large Scale Swindling Global Money Scamming) doesnt pan out, like for instance i am too good at it and get bored, and i end up having to work somewhere lame like the cia"
    nvl clear
    n "currently i have extracted a lot of valuable information from people using this method such as \"you are all stupid idiots who have bullcrap conversations about nothing and will go nowhere in life.\" which is a tid i actually found very interesting when i first found out about it" 
    n "today though, it's even more exciting. because now i get to see all the little insects in the school get caught in my web of lies"
    n "for a bit, i listen in intently. and then..."
    nvl clear

    cl "Do you think he's gonna get caught?? I mean cheating on an exam is one thing, but to break in and steal the answer sheet is just wild! I'd never expect a kid like him to do anything like that."
    

    n "well well well"
    n "it seems my plan has taken effect. maybe a little bit Too well, if that were even possible. im not sure where breaking in and stealing the answer sheet came from, but it makes itself a Welcome addition to the canon. besides, is it really \"lying\" or \"defamation\" if its something he would definitely do anyways and also he deserves it? i think not"

    n "nothing left to do but monitor the situation..."
    hide eliza 
    window hide 
    with dissolve
    nvl clear

    # end scene
    
    show overlay hallway with fade

    show eliza happy at left
    show emma happy at right 
    with dissolve

    em "LIZA!!!!!"

    ez "good evening, emma"

    em "Congrats again on placing second!!!"

    show eliza neutral

    ez "i think you mean \"first\" that is assuming were talking about the non cheater ranking and if we are not i think i would like to end this conversation before i get really upset but anyways thank you"

    n "unbenownst to her, i dont *really* feel thankful at all. but thats just the way emma is. its just too damn easy to pull one over on her." 
    
    n "in reality, i expunge any and all \"gratefulness\" toxins from my body once a year on thanksgiving (which i dont celebrate because i celebrate thankstaking instead) sort of like the purge"

    nvl clear

    show emma more confused

    em "Ohhh yeah I forgot. It's crazy!!! Can you believe that apparently he BROKE into the school to steal a bunch of stuff??? Guess he just decided to make a stop for the answer sheet as well."
    
    nvl clear

    show eliza neutral
    
    ez "i can definitely believe that because he has venom coursing through his veins which i have been trying to explain to you for literally like a year now but whatever i guess you learned your lesson now"

    show emma stareyed

    em "I know right!!! Isn't that cool???"

    ez "what"

    ez "no"

    ez "stealing is basically the least cool thing there is i would challenge you to name a single thing less cool than stealing. ill wait. they teach you this in school. they teach you this in Kindergarden. do you not remember the song?"

    show emma browraise

    em "Uhhhhh, no? Wouldn't I have been like 5? :p"

    show eliza pensive

    ez "wow"

    ez "you should listen to it again so you understand percisely what youre dealing with here"

    ez "because i cant promise ill be able to protect you when push comes to shove"

    show eliza neutral

    ez "im sorry"

    show emma tongue

    em ":ppp I can handle myself just fine, thank you!"

    show emma happy 
    
    em "Besides, you're making a mountain out of a molehill. I dunno, to me it's just really cool!" 

    hide emma happy 
    hide eliza neutral 
    with dissolve

    show emma arms together at center with dissolve
    
    em "Imagine the scene!! Partners in crime, Alex and Emma, on an epic bank heist!!!!"

    em  "There's a ton of close calls on the way there, but by just an inch, we manage to snag the shiny diamond! Then, after we've successfully made our great escape, we take off our masks and marvel at our prize. Then, he turns to me, stars in his eyes, and says the perfect words~"

    show emma colonthree blush at center

    em "You know... Emma... This may be worth 300 zillion dollars..... But from where im sitting........ The only gem i see is-" 

    show eliza neutral at left with dissolve

    ez "nothing about this scenario interests me or means anything to me at all. goodbye"
    # end scene

    hide eliza with easeoutleft 

    # elizas class ends, bell rings

    show emma confused
    hide emma with easeoutright

    show overlay classroom with fade

    cl "I really can't believe it. I always thought he was just a little nerd. But yeah, like I said. He broke into the school. And stole a bunch of stuff."
    cl "From the chemistry room."
    cl "To make drugs."
    
    n "wow. i always knew he had it in him. even though he didnt do it. which again is irrelevant to if its something he probably would do anyways. how does it feel, alex, to have people finally see the Real You"

    # emma enters the classroom

    show eliza smug silent at left
    show emma happy at right
    with dissolve

    play music "audio/peanutbutterIntense.ogg" fadeout 1.0 fadein 1.0

    em "LIZAAAAAAAAA!!!"
    nvl clear
    ez "can you please use your Inside voice. anyways. i have heard the craziest thing just now. you may want to strap yourself in. because it is a real doozy"

    show emma stareyed

    em "I KNOW I KNOW!!! HES A METHLORD!!!!!!!!!!!!!!!!!! AAAAAAAAAAAAAAAAAAAA"

    show eliza smug talking

    ez "yes. isnt it terrible. to think that him of all people would be up to something so evil. actually isnt that surprising"

    show emma confused

    em "WOWOWOWOOOW and hes ONLY a junior??!? You'd have to be super duper smart and plugged in to some reaaaally big players to manage something like that. And... Can you imagine? He must be LOADED!!!!!!!!!"
    
    show emma stareyed

    ez "any marriage i can think of involving a man who steals school chemistry supplies to cook crystal meth has ended in infidelity, broken families, and many lost lives"

    show emma browraise

    em "Huh???? How many of those do you know??"

    show eliza neutral

    ez "only one. but it was pretty bad"

    show emma colonthree

    em "Hmmmm......."

    show emma arms together

    em "AHHHH to hell with it!! The heart wants what it wants!"

    ez "ok. do not say i didnt warn you"

    # hear gasps from another class

    cl "Oh my god! The cops are here! Theyre arresting him right now!"

    show eliza confused

    show emma browraise

    hide emma
    hide eliza 
    with dissolve

    # eliza and emma go to see what happened

    show overlay hallway with fade

    # police have arrived to arrest alex, who looks extremely confused

    # emma gets between alex and the officer

    show alex neutral at right with dissolve

    show emma armsout at center with dissolve

    em "IF YOU WANT TO GET TO HIM YOU'LL HAVE TO GET THROUGH ME!!!!!"

    "Police Officer" "Ma'am, step aside. We have a warrant for his arrest."

    hide emma with fast_out_left

    show alex arrested at center with dissolve

    # the officer lightly pushes her aside, and she doesnt really do anything

    # they cuff him and bring him to the police station

    # end scene

    # later that night

    # alex is sitting alone in his cell twiddling his thumbs

    # suddenly, emma sneaks up next to his cell

    show overlay jailcell with Fade(4, 0.4, 1)

    hide alex

    show alex neutral at center with dissolve

    ax "..."

    em "PSSSST!!!"
    
    show alex at left with move
    show emma happy at right with dissolve
    # alex looks over. 

    show alex indignant

    ax "Huh??? What are you doing? How did you get in here??"

    show emma colonthree blush

    em "SHHHHH!! I'm here to bust you out!"

    ax "Youre shushing louder than I'm whispering! Also what??? You have to get out of here!"

    show emma sad

    em "No... I didn't come all the way here for nothing!" 

    show emma stareyed
    
    em "Come with me, lets make a run for it!!"

    ax "Emma, I didn't even do anything. They're not going to find any evidence, so I'll probably be out by tomorrow. God..." 
    
    ax "Midterms end and next thing I know a bunch of armed coppers are bringing me to the slammer in the middle of class, talking about \"suspicion of distribution of narcotics\" or something. I've never even seen a can of booze for gods sake!"

    ax "Now again, you should really get out of here before you get in trouble too!!"

    show emma confused

    em "Wow! You're really a natural! I almost believed you for a second."

    ax "I'm being serious!"

    show emma pursed

    em "Oh."

    em "Ok... I guess I should really leave then. But only on one condition."

    ax "Yeah?"

    em "When you get out, take me on a date."

    show alex neutral blush

    ax "What??? Um... Sure! But you really gotta get a move on!!"

    # emma looks estatic

    em "On it!! Seeya on the outside~"

    # emma leaves

    hide emma with easeoutright
    nvl clear
    show alex blushing at center with easeinleft
    $ persistent.ending_one_reached = True
    $ renpy.save_persistent()
    alexinternal "...Guess things could be worse?" # you can see him blushing a bit
    nvl clear
    scene cg ending1 with dissolve
    $ renpy.pause()
    menu:
        "Main Menu":
            return
        "Choose a different path":
            scene bg notebook
            show overlay hallway
            jump firstchoice
return

label confessed_to_katie:

    show emma sad at right

    show eliza neutral at left

    em "WHAAAAAAA!!?! You have to be joking!!! T_T"

    ez "no"

    show emma crying

    em "What did she say???"

    ez "i don't know. she probably started puking everywhere and dialing 9/11. hopefully they got there in time"

label secondchoice:
    show emma sad at right
    show eliza neutral at left
    

    em "Huh??? Be serious!!"

    show eliza happy

    ez "ok well i dont really know. she may not have given him an answer. the proposition is so laughable that i am not sure she really needs to"

    show emma colonthree

    em "You are such an ASS you know that right? My heart is in a million pieces now!!! And you're *really* not helping!!!!!"

    menu:
        "double down":
            pass
        "console her" if (persistent.ending_one_reached and persistent.ending_two_reached):
            jump route_3

    ez "ok i am sorry." 
    
    ez "i think you will be ok though because love is just like Chemicals and emotions and other things that are fake and we wouldnt think about anymore if we held value as a species and also sorry i know youre not gonna wanna hear it but he just really sucks anyways im telling you you dodged a bullet"
    show emma tongue
    em "You. Are. IMPOSSIBLE!! I'm leaving!"

    ez "ok. goodbye"

    hide emma with easeoutright

    show eliza smug silent

    hide eliza with dissolve

    n "the scene has been set"

    nvl clear

    # end scene

    # a few days later

    # emma and eliza at the end of a class, bell rings

    # n "A few days later..."

    # make the text above an image, just like a black screen with the text in the komika font works

    # idek if this matters tbh

    show overlay classroom with fade
    nvl clear
    show eliza neutral at left with dissolve
    show emma sad at right with easeinright

    em "Hey, Liza. Did you ever hear more about Alex and Katie? T-T"

    ez "no. did you"

    show emma tongue

    em "Well... Not really. I haven't even seen her since, well... Y'know."

    cl "Oh! I heard that Alex kid grossed her out so much she's skipping class now. Poor girl, haha!"

    show emma colonthree

    em "Poor??? UGGGHHH! What I'd give to be as \"\"\"poor\"\"\" as she is :p"

    hide emma
    hide eliza 
    with dissolve

    n "even when the universe conspires to Ruin my entire life for no reason, just as often the stars align to shield me from harm like a guardian angel. my divine protectors have now arranged for me the perfect coincidence. am i Supposed to thank them? as if i ever needed them to bail me out"

    nvl clear

    # end scene

    show overlay emptyclassroom with dissolve

    n "it seems my little problem will take care of itself from here. now all thats left to do is plan out my next offensive. with many textbooks. and Flash Cards. it has been dubbed operation \"Dont Also Lose On The Finals\" and its poised to be potentially one of the Deadliest events in human history"

    nvl clear

    # alex comes in

    show eliza pensive at left with dissolve

    show alex tongue at right with easeinright


    n "...perhaps besides what im about to do right now. Forgive me"

    hide eliza # eliza gets a cg here
    hide alex 
    with dissolve
    window hide dissolve
    nvl clear

    show overlay elizaaurafarming with fade
    

    ez "greetings, alex"

    show alex mouthopen at left with dissolve

    ax "Uhhm... Hi? How are you?"

    ez "amazing. How about you?"

    show alex blushing

    ax "Yeah! I wasn't expecting to get the top score. You did crazy as well! You should feel proud."

    ez "let us just \"cut the crap\" and skip the Niceties. because we both know very well the Game that we are playing here, no?"

    show alex mouthopen

    ax "Uhhhhh... I *don't* think I do? Sorry, but did I do something to upset you? My bad if so."

    ez "feigning ignorance. a possibility i already calculated far before you even barged into my vicinity. but you will have to think Bigger and Better if you want to wriggle your way out of this conundrum like the little worm you are"
    
    ez "because, dear alex, your days are numbered"

    show alex indignant

    ax "Huh??? Are you threatening me?????"

    ez "no. im actually just Warning you. easy mistake. i dont know if you got the memo yet but rumor has it you asked out katie, and she got so creeped out she had to go to the hospital or something. and now shes skipping school to avoid you"

    show alex arms up

    ax "That's not true!! That never happened! I've only spoken to her like twice!"

    show alex indignant

    ez "now now. dont shoot the messenger. im just here to deliver News. that some other person made up."

    ez "anyways, just out of curiosity, how do you plan to spend you last days before your total exile from society?"

    show alex mouthopen

    ax "Ok, well. I mean it sucks that people believe fake embarassing stuff about me now. But I think you're kind of overblowing it. I mean I'll live, its not like it's the end of the world or anything."

    ez "it is. for you. it is so embarassing that it is hilarious that you have failed to figure that out. i have not quite cracked the case on how to laugh properly yet."
    ez "because i have been too busy. but if i had, you would see that i am just absolutely dying right now. your future has been. \"put in a pack.\" as the cool kids might say."

    show alex indignant

    ax "How the heck could this ruin my entire future?"

    ez "you really dont know?"

    show alex arms up

    ax "No!"

    show alex indignant

    ez "wow. you really are quite dense. let me dumb it down to your level. emma like alex. emma think alex like other girl. emma go BIG angry and ruin alex life. capisce?"

    show alex neutral blush

    ax "Emma likes me??"

    show alex neutral

    ez "huh"

    ez "wow so you really are an idiot i already knew that but like jesus"

    ez "you seriously didnt know"

    show alex indignant

    ax "No??"

    ez "how"

    ez "she only ever talks about you and like very loudly she actually Very Loudly shouts about you in the hall not even all that far away from you a lot of the time. how did you never notice this"

    show alex arms up

    ax "I don't know?? I mean I heard stuff like that a few times I guess but I didn't really think that hard about it. I honestly assumed maybe she was just making fun of me or something. I mean, she's like, WAY out of my league."

    show alex mouthopen
    
    ax "Ok ok also, why do you think she would try to ruin my reputation cuz of any of this also? And like why do you think she even has the ability to completely destroy my future like you're saying?"

    ez "hmmm oh i dont know perhaps because she Does. you see, she has connections everywhere. and whatever she wants, its safe to assume, she gets."

    show alex indignant

    ax "Ok, so like, is she in the mob???"

    ez "no. but she has allies in this school everywhere you look"

    show alex arms up

    ax "Like, friends????"

    ez "in a manner of speaking, yes"

    show alex indignant

    ax "Do you think she's going to sic them all on me over this, and then like, what, they're all just gonna conspire together to ruin me forever?"

    ez "yes. percisely. how did it take you This long to connect the dots"

    show alex arms up

    ax "What??? That doesn't even make sense."

    show alex mouthopen

    ax "I mean she isn't even like. I mean, I don't know doesn't like she just have a pretty normal amount of friends, maybe a little more? And half of them are in the Zodiac club, so not really the scariest girls I've seen."

    ez "first of all. i would not underestimate the zodiac club. for your own safety. because i will let you in on a little secret. despite what they told the teachers, it's not *really* about zodiac signs. do with that what you will"

    ez "second of all. ok. lets say she only has what like 30 friends. if 30 people all come together and ambush you and beat you to death until youre nothing but a bloody pulp, could you give me a rough estimate your odds of surviving?"

    show alex indignant

    ax "Do you seriously think she would or is even capable of doing that?"

    ez "potentially. that's why it's best to stay on her good side. like I do. because you dont want to test her and find out"

    ax "Ok, Whatever. Let's just say you're right."

    show alex arms up
    
    ax "Is there any reason I wouldn't just go up to her and clear things up?"

    show alex indignant

    ez " "

    ez "yes because that would be a terrible idea. i can guarantee that it would only make your current predicament much, Much worse."

    ax "And how do you figure that?"

    ez "sorry. but you will have to ask me again later. which you should. because i am telling you, i am really your last chance at survival here"

    ax "Ok, cool, whatever that means. Good talk, byebye now."
    hide alex
    window hide 
    with dissolve
    # end scene
 
    nvl clear
    show overlay cafeteria with fade

    n "tch! he thinks he's just gonna squirm out of this. it's true, he could completely foil my efforts. and despite my impeccable subterfuge, it seems he does understand what the move is he has to make. but, there still is a line of attack. he doesn't know where emma is at most or maybe any given times. there's still time to dig his grave. my only move now is to Escalate, as soon as possible"

    n "think, eliza, think!"

    cl "Honestly, I think I feel the most for her mom. It's never gonna be the same around here."

    cl "I just never thought of what it'd feel like to find out someone you knew was killed. It doesn't even feel real."

    cl "Is he here today??? I hope I get to see that little four eyed monster get cuffed up in front of everybody!"

    n "yes..."

    n "thats it..."

    n "the monster that was inside him all along has finally been revealed to the world"

    n "and all i have to do now is accelerate his demise"
    nvl clear
    
    show overlay elizatable with fade

    ez "ATTENTION!! if you care about bringing justice for katie and her family, then i suggest you listen closely"

    ez "for too long, this wolf in sheeps clothing has been allowed to walk among us"

    ez "as for how long he was planning this, no one may ever know"

    ez "this may not even be the first time. but what we can say for certain. is that if immediate action is not taken. it will certainly not be the last"

    ez "you may think hes gone insane, but i promise. he will kill again!"

    # cafeteria gasps

    cl "GASP!"

    ez "now, we all know who im talking about, but theres something no one else has quite pieced together yet. you see, the man in question has a secret identity. he is also known to many even outside this school"

    ez "as the Zodiac Killer. now why do i say that? becau-"

    # sfx of fangirl shrieks NOTE
    
    nvl clear
    show overlay cafeteria with fade
    show eliza confused at left with easeinleft
    ez "...."

    play sound "audio/screams.wav"
    while renpy.music.is_playing(channel="sound"):
        $ renpy.pause(0.1)

    
    ez "what is happening exactly"

    # emma comes up to her

    show emma confused at right with easeinright

    em "LIZALIZALIZALIZALIZALIZAAAAAAAAAAAAAAAA!!!!"

    em "IS IT TRUE????!? ISITTRUEISITRUEISITRUE?!?!?!?@!!"

    show eliza neutral 

    ez "um"
    
    ez "yes"

    ez "its terrible. and he needs to be locked up. before he claims more lives. this town will never be the same"

    ez "why do you sound Excited"

    show emma stareyed

    em "ARE YOU CRAZY??? I'M THE ONE THAT FOUNDED THE ZODIAC CLUB YOU BIG DUMMY!"

    ez "what"

    ez "so shouldnt you guys of all people be tackling him to the ground and beating him with batons then"

    show emma browraise  

    em "What exactly do you think the zodiac club is??"

    show eliza pensive

    ez "uhh"

    show eliza neutral

    ez "like a taskforce"

    ez "or something"

    ez "why arent you trying to capture him. why are you just Standing there"
    show emma stareyed
    em "CUZ THE ZODIAC KILLER IS THE DREAMIEST MOST PERFECT GUY EVER!!!! AND HES BEEN MY CRUSH ALL ALONG!!!!!!! AAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    show eliza neutral
    ez "what"

    ez "ok maybe trying to make sense out of anything any of you people think or do has been a complete waste of time. and i should give up on being a manipulator and pick up knitting or something"
    
    ez "it was fun while it lasted. but now i am so bored. so i will be leaving now. good bye"
    show emma happy
    em "SEEYA!!!~"
    hide emma with easeoutright
    # end scene
    hide eliza 
    window hide
    with dissolve
    show overlay hallway with fade
    
    nvl clear
    n "*alex opens his locker to find it stuffed with love letters*"

    show alex tongue at center with dissolve
    # he looks overwhelmed 

    # he sees emma pass by and calls out to her

    show alex neutral

    ax "Oh! Hey, uh, Emma!"

    show alex at left with move
    show emma pursed at right with easeinright
    show emma arms together 

    show alex mouthopen

    ax "Could we maybe talk? Um... alone? If that's not too weird or anything."

    show emma colonthree blush

    em "OF COURSE!!!"

    hide alex
    hide emma 
    with dissolve

    show overlay emptyclassroom with fade
    show alex neutral at left
    show emma stareyed at right

    # they enter the empty classroom

    show emma confused

    em "What's going on??? :3c"

    ax "Ok, well... God, this is all so weird. Basically, Eliza told me a lot of crazy stuff. And I thought she was out of her mind. But after all the things that've been happening, I don't really know for sure what's real and what's not."
    show emma stareyed
    ax "So I'm sorry if this is awkward, but she told me you'd be upset with me because people think I asked out Katie, well, apparently people think I killed Katie and I'm like this famous serial killer or something. But basically, none of that is true. It's all just dumb rumors. Are we good?"
    show emma sad
    em "Really???"

    show alex mouthopen

    ax "Why do you look dissapointed??"

    em "Sorry!! I just uhh, get really excited about dumb stuff. I don't know!"

    show alex neutral

    ax "Umm. That's fine, I guess. But no, sorry if you were expecting something else, but the truth is I'm just not really that interesting of a person."

    show emma happy

    em "Don't say that!! I'm sure there's loads of interesting things about you!!"

    show alex tongue

    ax "Oh yeah? Like what."

    show alex neutral 

    em "Ummm, wellllll. I just don't know you that well!!! But I'm sure if I did, you'd have tons of cool stories and all that kinda stuff."
    show alex neutral blush
    ax "Would you uhh... Like to, get to know me better?.."
    
    show emma arms together

    em "I would!!"
    show alex neutral
    ax "Then, if it's ok with you, I'd like to get to know you better too."
    show emma stareyed
    em "So its a date!?!???!"

    show alex neutral blush

    ax "Huh?? Oh.. Um."

    show alex blushing
    
    ax "Sure!"

    show emma colonthree blush

    em "REALLY???!?!?"

    show alex neutral blush

    ax "Yes really. You're super pretty."
    
    show alex love 

    ax "I never would have even considered you giving me the time of day."

    show emma stareyed
    
    em "WOWOWOWOOWWW~ You really mean that??"

    show alex neutral blush

    ax "Um, yeah."
    show emma pursed
    em "Actually wait, I do have one question."

    ax "What is it?"
    show emma 
    em "You saw all the love letters in your locker, half the girls in our grade would date you in a heartbeat. So um... I guess I'm just curious as to why you'd pick me specifically?"
    show alex neutral
    ax "Well I mean. I don't know..."
    $ persistent.ending_two_reached = True
    $ renpy.save_persistent()
    ax "They don't really want to date me. They want to date the zodiac killer. And I don't really feel like I could be a good zodiac killer."
    show emma happy
    em "Well I like you, serial murderer or not!!!"
    show alex indignant
    ax "I don't think you should still like me even if I was killing people, but still, thank you!!"
    show emma colonthree blush
    ax "Anyways, we should both probably get going. I'll see you around?"
    show emma stareyed
    em "Yep!!! Buh-bye~"

    nvl clear
    scene cg ending2 with dissolve
    $ renpy.pause()
    menu:
        "Main Menu":
            return
        "Choose a different path":
            if (persistent.ending_one_reached and persistent.ending_two_reached):
                scene bg notebook
                show overlay hallway
                jump secondchoice

            else:
                scene bg notebook
                show overlay hallway
                jump firstchoice
return

label route_3:

    show overlay hallway with fade

    show eliza neutral at left with dissolve

    show emma crying at right with dissolve

    ez "ok. i am sorry. i am not particularly used to people coming to me with their Feelings nor do i quite understand what those exactly are to begin with. can you please explain to me whats Going on with you"

    hide emma crying with dissolve
    
    show emma tongue at right with dissolve

    em "Wellll, I mean, I don't really know what I'm supposed to explain... Have you ever like, liked someone?"

    ez "no. why on earth would i ever do that"

    hide emma tongue with dissolve

    show emma browraise at right with dissolve

    em "No one chooses to fall in love! It just kinda happens. Sometimes you don't even realize it until you're already in deep :p"

    hide eliza neutral with dissolve

    show eliza happy at left with dissolve

    ez "you are basically describing to me the same process in which a frog lets itself get boiled to death. as if it is somehow desireable." 
    ez "so if you want advice from me, i would just say to perhaps think about that. or just find yourself another male to boil to death with. which might sound harsh. but i meant it with Love"

    hide emma browraise with dissolve 

    show emma colonthree at right with dissolve

    em "There's no other \"males\" to boil to death with!!! Have you seen the average guy in this school??? They're all animals!! I'd rather boil to death all by myself!!"

    hide eliza happy with dissolve

    show eliza nefarious at left with dissolve

    ez "now now. that will not be necessary. because actually. i have just now thought of a solution"

    hide emma crying with dissolve

    show emma pursed at right with dissolve

    em "Oh??"

    hide eliza nefarious with dissolve

    show eliza happy at left with dissolve

    ez "there is an old saying. and its opposite. that goes, \"if you cant join them, beat them.\" do you See where im going with this?"

    hide emma pursed with dissolve

    show emma tongue at right with dissolve

    em "Not really :p"

    hide eliza happy with dissolve

    show eliza nefarious at left with dissolve

    ez "cold. hard. revenge."

    hide eliza nefarious with dissolve

    hide emma tongue with dissolve

    show eliza happy at left with dissolve

    show emma browraise at right with dissolve

    em "Hmmmmmm... I dunno!!!"

    em "I'm not really that type of girl... Plus, technically, he didn't even do me wrong :p"

    hide eliza happy with dissolve

    show eliza smug silent at left with dissolve 

    ez "or did he"

    hide emma browraise with dissolve

    show emma pursed at right with dissolve

    em "Did he?"

    hide eliza smug silent with dissolve

    show eliza smug talking at left with dissolve

    ez "think about it, emma. you have what is probably the Least subtle crush anyone has ever had on another human being. and as we all know, romantic queues dont Usually go over guys heads. so he knows very well you were into him. but still went for another girl"

    hide emma pursed with dissolve

    show emma sad at right with dissolve

    em "I guess... Isn't that his right though? It's not like he wanted to hurt my feelings."

    hide eliza smug talking with dissolve

    show eliza happy at left with dissolve

    ez "or did he"

    hide emma sad with dissolve

    show emma crying at right with dissolve

    em "Did he???"

    hide eliza happy with dissolve

    show eliza neutral at left with dissolve

    ez "if you ask me, which you should, i think it is Very possible. perhaps even so possible that it 100\% Did happen and you should take it very personally. as if he came up to you punched you in the face"

    hide emma crying with dissolve

    show emma tongue at right with dissolve

    em "That is kinda what it feels like, y'know, in my heart. Alright, well, I'm not sure I completely follow you. But I guess maybe we could do something small and harmless." 

    hide emma tongue with dissolve

    show emma arms together at right with dissolve
    
    em "Just to help me cheer up >:3c"

    hide eliza neutral with dissolve
    
    show eliza smug silent at left with dissolve

    ez "splendid. i already have something in mind"

    hide emma arms together with dissolve

    hide eliza smug silent with dissolve

    n "ok. i am now off the phone with Ms GoodyTwoShoes representative of PussyAssBitchesHugeFuckingCowards incorporated and am now reporting back to my only superior in the world (me) ok so basically we didn't get quite as sweet a deal as we were hoping for but our foot is now wedged firmly in the door and you could never make it budge unless you filed a Restaining order which would be more annoying than just giving me what i want in the first place"

    n "now all thats left to do is push her Psychological buttons, which, speaking of video games, should not be too hard for someone of my calibur. because. call me a strange orange lizard with fire on its tail the way i am a \"Charm Master\""
    nvl clear
    n "you know, i actually almost feel Bad for tricking her into thinking another girl stole her crush. and then abusing her trust in me. in order try to ruin someone elses life. for my own selfish ends. i am just about this close to feeling bad over it. but as they say, \"Close\" only counts in horseshoes and hand grenades. the sorts of things i stay Far away from"

    # end scene
    hide overlay hallway with fade
    show overlay classroom with fade

    show emma stareyed at right with dissolve

    em "PSSST!! Liza, should I go for it??"

    show eliza neutral at left with dissolve

    ez "proceed"

    hide eliza neutral with dissolve

    hide emma stareyed with dissolve
    
    show emma confused more at center with dissolve

    em "Hey, did you hear about that whole Alex and Katie thing??"

    cl "Nah, what happened?"

    em "Apparently he asked her out!"

    cl "Oh, huh. Was there, like, something else that happened?"

    em "Well sorta. She hasn't been in for like a day or 2 right? Word is she's playing hooky cuz he totally grossed her out!!"

    cl "...Aren't you like, super into him or something?"

    hide emma confused with dissolve

    show emma pursed at center with dissolve

    em "What??? EW!! No! Don't remind me! That was just a phase, believe me, I'm WAY over him now."

    cl "If you say so."

    hide emma pursed with dissolve

    show emma stareyed at right with dissolve

    em "PSSST!! Liza, how'd I do??"

    show eliza happy at left with dissolve

    ez "you did well my pupil but we still have a long road ahead of us. how shall we expand on our campaign of deception. we could say that perhaps he still watches childish cartoons for Babies. or to build on that idea. perhaps he even still wears diapers"

    hide emma stareyed with dissolve

    show emma browraise at right with dissolve

    em "Huh?? Those sound boring!"

    hide emma stareyed with dissolve

    show emma crazy at right with dissolve
    
    em "I wanna BURY him!!!"

    hide eliza happy with dissolve

    show eliza confused at left with dissolve

    ez "uh huh"

    ez "what exactly do you mean by that"

    show emma tongue at right with dissolve

    em "Honestly, I'm just embarassed I was ever into him to begin with!!! I mean look at him! I'm way out of his league!! I have no idea what the hell I was thinking!" 
    
    hide emma tongue with dissolve

    show emma stareyed at right with dissolve

    em "Lets go for something REALLY bad!!!"

    hide eliza confused with dissolve
    
    show eliza neutral at left with dissolve

    ez "well yes this is basically exactly what i was trying to explain to you"

    hide eliza neutral with dissolve

    show eliza happy at left with dissolve

    ez "here stands before me a Fine Maiden fainting out of Love Shock every time she sees a piece of dog poop on the ground. do you understand why this situation was making me Very frustrated"

    hide eliza happy with dissolve

    show eliza smug talking at left with dissolve

    ez "and just like dog poop, he is about to get absolutely Smeared. as we ruin his good name"

    hide emma stareyed with dissolve

    show emma pursed at right with dissolve

    em "Ew."

    hide eliza smug talking with dissolve

    show eliza pensive at left with dissolve

    ez "sorry. that was actually a very regrettable thing to say"

    hide emma pursed with dissolve

    show emma happy at right with dissolve

    em "I don't actually care, it was funny! You're really funny, Eliza." 
    
    em "Y'know I feel bad for never telling you. But you're a super cool girl! and I've always thought so."

    hide eliza pensive with dissolve

    show eliza confused at left with dissolve

    ez "huh"

    hide emma happy with dissolve

    show emma stareyed at right with dissolve

    em "Like, you're just so sure about everything. You never let anything dumb get you down, not like I do. And you just don't give a shit about what anyone thinks. It's cool!!"

    hide eliza confused with dissolve

    show eliza pensive at left with dissolve

    ez "i am not exactly sure how to respond to that"

    ez "also. it is sort of Odd hearing you swear"

    hide emma stareyed with dissolve

    show emma sad at right with dissolve

    em "Oh!!! Is it bad??"

    ez "um"

    ez "no"

    ez "i mean i guess i dont understand exactly what youre asking me but no it doesnt bother me. it is just surprising. is all"

    hide emma sad with dissolve

    show emma arms together at right with dissolve

    em "Fuckshit bitch dicks piss!!!"

    hide eliza pensive with dissolve

    show eliza neutral at left with dissolve

    ez "ok. please never do that again"

    hide emma arms together with dissolve

    show emma sad at right with dissolve

    em "Uhmm... Understood!!"

    hide emma sad with dissolve

    show emma happy at right with dissolve

    em "Anyways, I guess we should probably get going now."

    hide emma happy with dissolve

    show emma arms together at right with dissolve

    em "Next time I see you, I'll have thought up something that'll *blow you away!*"

    hide eliza neutral with dissolve

    show eliza happy at left with dissolve

    ez "ok. i am looking forward to it"

    hide emma arms together with dissolve

    show emma happy at right with dissolve

    em "Byebye!!"

    hide emma happy with dissolve

    ez "toodles"

    hide eliza happy with dissolve

    n "ok. i do not know exactly what the Fuck is going on with her. but i guess i am getting exactly what i wanted. so i cant complain. even though i think i am going to anyway"

    n "it is nice that she has finally Recognized my Authority as Top Dog. it makes me feel seen and respected and Powerful. but. and i cannot believe i am saying this. maybe a little Too powerful."

    nvl clear 
    
    n "i did not ever think of this. but if someone hangs on to your words and opinions very strongly it actually sort of feels like a big uncomfortable Weight as if what i say has a Large effect on someone elses emotional state or how they see themselves which could be Bad considering i am just a teenager whos opinions on things maybe should not be taken to heart but thankfully my opinions on everything are objectively correct so that doesnt matter."

    n "i am also slightly Scared of her, not in a way that would imply that i am a perhaps a coward. more like how God sometimes fears his own creations. i will just make sure she lets me steer the ship on this operation and she does not swerve us into any Monkey Business that could potentially be undesirable. legally or otherwise"

    nvl clear

    n "i dont know exactly why i care though. because honestly. now that shes over her phase with my Arch Nemesis i kind of Dont really remember why i even care about him in the first place. he is actually kind of very boring. maybe i was just tired of having his name screeched in my ear everyday. and now that thats not a concern i can rest easy. im glad she has an extreme vitriolic vendetta against him, because thats about as good as proof as any that you are completely and totally Over someone"

    n "also something happened to me when she was talking about how awesome i am. inside my Stomach. i have never felt it before, and i did not like it. i assume there are Pills i can take so that that does not happen again"

    nvl clear

    # end scene

    hide overlay classroom with fade
    show overlay cafeteria with fade

    show emma stareyed at right with dissolve

    em "HEY!!! Liza!!! Been looking for ya!"

    show eliza happy at left with dissolve

    ez "hello. you mentioned something about an idea that would, \"rock my socks off.\" so to speak. i am just itching to hear what you have cooked up for me"

    show emma crazy 

    em "Yeah!!!! I'm gonna get up on the table and tell the whole school that hes gonna kill everyone!!!! I brought a gun to school and put it in his bag while he wasn't looking!" 

    hide eliza happy with dissolve

    show eliza confused at left with dissolve

    ez "um"

    ez "are you serious. because that sounds" 

    show emma crying at right with dissolve

    em "It sounds what??? Do you think I shouldn't?????"

    ez "er"

    hide eliza confused with dissolve

    show eliza neutral at left with dissolve

    ez "no"

    hide eliza neutral with dissolve

    show eliza happy at left with dissolve

    ez "that is perhaps the Best idea i have ever heard in my entire life. perhaps even a little Too good. so let us take a second to think of how best to go about it before we proceed. can you follow me somewhere? we need to talk Strategy"

    hide emma crying with dissolve

    hide eliza happy with dissolve

    show emma colonthree at right with dissolve

    em "Ok!!! So what's our plan!! >:3c"

    show eliza pensive at left with dissolve

    ez "um"

    show eliza neutral
    
    ez "im sorry. i dont want to plant a gun anywhere. that is a really bad idea that you should not do under any circumstances"

    show emma sad

    em "You think so????? T_T"

    ez "yes. but do not be sad. also. the reason i brought you here all alone. was so that i could confess some Stuff to you. ive realized some things about myseelf. about how i feel about you, and, well, about us."
    ez "this is very hard for me to say. it may change how you see me, or Permanently alter our friendship. but i have to be honest, to myself and to you"

    show emma browraise

    em "...Wuhhh?"

    show eliza blushing mouth closed

    show emma pursed

    ez "the truth is..."

    show eliza blushing mouthopen
    
    ez "from the very first moment you spoke to me"

    show eliza neutral
    
    ez "i have been Manipulating you"

    show emma browraise

    em "What???? How?"

    ez "in every way. im sorry. but our friendship. this whole time"
    
    ez "its all been fake"

    show emma sad

    em "I don't understand... What do you mean fake??"

    show eliza pensive

    ez "do you know why i helped you out with homework for the first time"

    em "No?"

    ez "well neither do i. but do you know why i helped you out the second time"

    em "No."

    show eliza neutral

    ez "it was to see if you would keep on helping me if i did. i didnt even think twice about you as a person, because it was never about you to begin with. so i am sorry"

    show emma browraise

    em "That..."

    show emma pursed

    em "What?... That doesn't make even a little sense."

    ez "what"

    ez "how"

    show emma browraise

    em "We were both helping eachother. It was a mutual thing."

    show eliza pensive

    ez "mutual for you, but, and im sorry again, not for me"

    show emma colonthree

    em "That's not how something being mutual works!!"

    ez "ok. you have a point. but still. that is truly how i was thinking about it at the time. atleast" 
    
    ez "and also, i think maybe i am a bad influence on you"

    show emma sad

    em "Why?"

    show eliza pensive2

    ez "because you were such a good little girl only a few days ago, and then i convince you to do this and to do that. and now all of a sudden youve brought a gun to school"

    em "..."

    show emma tongue

    em "Ok, yeah... I don't really know what I was thinking there."

    show emma sad

    em "But um..."
    
    em "Do you not like it?"

    em "The new me?"

    show eliza neutral

    ez "the new you?"

    em "Umm."

    show emma tongue

    em "I dunno"

    show emma idk

    em "I'm not afraid to swear now, I'm not afraid to do crazy shit, I'm not worried about trampling over other people anymore." 

    show emma sad
    
    em "I figured you would..." 

    show emma pursed
    
    em "Be proud?"

    show eliza pensive2

    ez "..."

    show eliza neutral

    ez "i dont want you to try to impress me, and i dont care if you swear or not. or anything like that"

    ez "i dont think you really changed"

    show eliza pensive

    ez "i think. youre just really upset right now"

    show emma browraise

    em "Huh? About what??"

    show eliza neutral

    ez "emma, youre not *really* over him, are you?"

    show emma colonthree

    em "Of course I am!!! That little four eyed fucker? What are you trying to say??"

    ez "pensive"

    ez "well"

    ez "i just dont think that you would really say things like that if you didnt care anymore"

    em "I-"

    show emma sad

    em "..."

    em "I guess, maybe you do have a point..."

    show eliza blush

    ez "oh. thats the other thing. i lied about the katie thing"

    show eliza pensive2

    ez "sorry"

    show emma colonthree

    em "WHAT??????? WHY???"

    show eliza confused2

    ez "um"

    show eliza pensive2

    ez "i guess i dont actually know"

    show eliza neutral

    ez "i was upset that he stole first place from me. but also. i dont really know if i care about that anymore. and i am starting to wonder to what extent i ever really did"

    show eliza pensive

    ez "i think maybe i hated him because i was just tired of hearing you talk about him all the time. and i felt like if you ended up getting with him. you would probably just end up forgetting about me"

    show emma sad

    em "I would never do that!"

    ez "ok"

    show eliza neutral

    ez "thank you"

    em "You really thought so little of me??"

    ez "no"

    show eliza pensive

    ez "i guess..."

    show eliza pensive2

    ez "hm."

    show emma browraise

    em "?"

    show eliza neutral

    ez "could we maybe continue this conversation Another time?"

    show emma colonthree

    em "No!!"

    ez "why not"

    show emma colonthree blush

    em "Because we need to talk!! Now!"

    show eliza pensive

    ez "ok"

    ez "well um"

    show eliza pensive2

    ez "can you just not tell anybody anything i say"

    show emma tongue

    em "Well duh."

    ez "ok"

    show eliza pensive

    ez "um"

    show eliza neutral

    ez "i never thought badly of you. but ive always felt like you were much greater than me. as a person. so it was strange to me that you wanted to be my friend. and i assumed i would never be your priority. if there was someone else that you were more excited about"

    show emma sad

    em "Why do you think that??"

    ez "why do i think what"

    em "That I'm so far above you?"

    show eliza pensive

    ez "i dont know"

    ez "you have so many friends, you get along with everyone, you always get so excited over everything"

    show eliza neutral
    
    ez "you seem really happy"

    show emma browraise2

    em "I... I feel like that's all pretty normal. I don't feel like I'm special or above anyone else." 

    show emma sad
    
    em "Is that how you see me?"

    ez "well yeah"

    ez "ive always envied you and your normal life" 

    show eliza pensive2
    
    ez "so much. that it actually kind of hurts"

    show emma colonthree blush

    em "Why do you need to be normal? I don't want a normal Liza!"

    show eliza neutral

    ez "i want a normal liza"

    show eliza pensive

    ez "i dont want to feel like a manipulator or a bad guy or get angry or look down on anyone. and i dont want to feel like a different species than everyone else."
    
    ez "do you understand? it really hurts"

    show emma sad

    em "..."

    em "Liza..."

    show eliza neutral

    ez "sorry"

    em "You shouldn't apologize."

    em "I don't know what to say. That's not how I see you, not at all."

    ez "what do you mean"

    show emma idk

    em "Why do you think I started acting all weird? This whole time, all I really wanted was to be like you."

    ez "huh"

    ez "i dont want you to be like me"

    show emma colonthree blush

    em "But I want me to be like you!! My whole life, I've always felt like just another girl. And I thought, if only I just found the one, and somebody finally chose me, I'd finally feel like I was special instead of just a throwaway."

    show emma tongue

    em "But that never happened, and that only made me feel worse."

    show emma stareyed
    
    em "But you don't even care about things like that! You compare the things I want so bad i lose sleep at night to being boiled alive in a pot without even thinking twice about it and then move on with your life without a care!! Why wouldn't I want to be like you? Oh, you're also super duper funny, for the record!"

    ez "is that really what you think?"

    em "Yes!!!"

    show eliza pensive2

    ez "   "

    show eliza blush    

    ez "sorry"

    show eliza tears

    ez "im not crying. theres just. Something in my eye"

    show emma happy

    em "Silly..."

    hide emma with dissolve
    
    hide eliza with dissolve

    # emma wipes her tears, insert cg

    ez "   "

    ez "um. emma"

    em "Yeah?"

    ez "i love you"

    show emma colonthree blush at right with dissolve

    em "DAWWWW!! I love you too, Liza!"

    show eliza blush at left with dissolve

    ez "that feels"

    ez "really. really good. to hear you say"

    ez "but. i dont know if we really mean the same thing. when we say that"

    show emma browraise

    em "Huh? What do you mean?"

    ez "I kind of meant. as more than a friend"

    show emma pursed

    em "Like..."

    show emma happy

    em "A best friend?"

    ez "um"

    ez "i kind of meant love as in. the kind where you hold hands. and maybe one day get Married"

    show emma sad

    em "Huh?????"

    show emma browraise

    em "But we're both girls?"

    show eliza confused2

    ez " "

    show emma stareyed

    em "YOU CAN DO THAT???????????"

    ez "um"

    ez "i believe so"

    ez "yes"

    # bell rings sfx

    show emma happy

    em "Oh!!! Looks like lunch is over!" 

    em "We'll definitely talk later! God, that never even crossed my mind!!"

    show emma confused

    em "Oh! Before I leave-"

    hide emma with dissolve
    hide eliza with dissolve

    # emma kisses eliza, insert cg

    em "Seeya!!!!<3"

    nvl clear
    scene cg ending3 with dissolve
    $ renpy.pause()

    return
    # SUPER ANIME RUMOR SIMULATOR: TRUE END
