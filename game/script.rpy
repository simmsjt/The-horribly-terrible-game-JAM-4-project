# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
#define alien = Character("Alien", color="#c8c8ff", callback=text_sounds)
#define ezn = Character("Eliza", kind=nvl, color="#c8c8ff",cb_name="Eliza",callback=text_sounds)
define n = Character(None, kind=nvl)
define ez = Character("Eliza", color="#c8c8ff",cb_name="Eliza", callback=text_sounds)
define em = Character("Emma", color="#c8c8ff",cb_name="Emma",callback=text_sounds)
define ax = Character("Alex", color="#c8c8ff",cb_name="Alex",callback=text_sounds)
define alexinternal = Character("Alex", color="#c8c8ff",kind=nvl,cb_name="Alex")
define d = Character("Doug", color="#c8c8ff",cb_name="Doug",callback=text_sounds)
define cl = Character("Classmate", color="#c8c8ff",  what_italic=True)

#Eliza Sprites
image eliza smug silent = "eliza/elizasmugsilent.png"
image eliza smug talking = "eliza/elizasmugtalking.png"
image eliza neutral = "eliza/elizaneutral.png"
image eliza happy = "eliza/elizahappy.png"
image eliza confused = "eliza/elizaconfused.png"

#Emma Sprites
image emma happy = "emma/emmahappy.png"
image emma confused = "emma/emmaconfused.png"
image emma confused more = "emma/emmaconfusedmore.png"
image emma stareyed = "emma/emmastareyed.png"
image emma tongue = "emma/emmatongueout.png"
image emma armsout = "emma/emmaarmsout.png"
image emma sad = "emma/emmasad.png"
image emma crying = "emma/emmacrying.png"

#Alex Sprites
image alex neutral = "alex/alexneutral.png"
image alex arrested = "alex/alexarrested.png"
image alex love = "alex/alexlove.png"
image alex blushing = "alex/alexblushing.png"
image alex tongue = "alex/alextongueout.png"

#Other Sprites
#image doug = Placeholder("Doug")
#image alien = "alien.png"

#the backgrounds are technically overlays, but they are used as backgrounds so i put them here
image overlay classroom = "bg/classroom.png"
image overlay cafeteria = "bg/cafeteria.png"
image overlay hallway = "bg/hallway.png"
image overlay jailcell = "bg/jailcell.png"

define config.nvl_paged_rollback = True

define fast_out_left = MoveTransition(0.2, leave=offscreenleft)

default preferences.volume.sfx = 0.6

# The game starts here.
label start:
    scene bg notebook
    show overlay classroom

    menu:
            "route 1":
                jump cheat
            "route 2":
                jump confessed_to_katie
            "route 3":
                pass #jump route_3
            "intro":
                pass

    n "greetings. my name is Eliza. "
    
    show eliza smug silent at center with dissolve

    n "i have never had a friend, and i never plan to."

    n "every \"conversation\" i have ever had exists as a Permanent stain on my very being."

    n "sometimes i wonder if the reason no one talks to me is not infact due to me being a Stone Fucking cold lone wolf but because others can see underneath, into the core rottenness of my soul and my internal mind palace."

    n "but every single time, i rest assured that this is not the case. because it would be impossible, as i am a Master Manipulator."

    n "exhibit a \"Emma\""

    nvl clear

    n "the connection me and the \"emma\" human share may appear to bumbling baffoons such as her and any outside observers as something resembling the social cancer known as \"friendship,\" but this is just one out of many simple ruses in my arsenal."

    n "you see, unbenownst to her or anyone else, to me she is something More than a friend, she is my \"Mental Subject.\" in other words, my pawn."

    n "it all started with on a mere whim. i, for whatever godforsaken reason, probably pity, decided to help her out with some homework."

    n "this decision would eventually prove to have a much higher Return On Investment than initially anticipated, as one day, unprompted, she came up to me and returned the favor. free of charge. and i thought to myself, \"wow, is this girl a sucker or what?\""

    n "so i decided to help her again, to see if she'd fall for it a second time. lo and behold, she did. "

    nvl clear

    n "with every ring of pavlovs bell, she ran tail-wagging straight to her food bowl with the biggest stupidest grin on her face, somehow completely oblivious to the fact that i was taking her for a ride."

    n "and as this went on, she seemed to have developed some sort of odd affinity for me. i couldnt explain it myself, but thats just how the cookie crumbled."

    n "fine by me, because shes friends with the entire grade and could therefore Ruin anyone she so desires with a snap of her finger. an ability that now basically belongs to me by extension"

    n "thats how i ended up in a friendship-adjacent situation, despite my best efforts."

    n "but enough about that, as far more important things are at hand."

    nvl clear

    n "today is the day the midterm results come in, and the fruits of my labor are finally within my grasp."

    n "because i came in first."

    n "i don't even need to look at the board."

    n "i could just close my eyes."

    n "infact, i think i will do just that. because i am just so sure of myself and would never be Afraid to look at outcomes i possess 100\% steel reinforced confidence in or anything like that"

    nvl clear

    n "thats it!"

    n "i can see it so clearly, inside my own mind."

    n "its so beautiful!"

    n "and whats that? i think i hear something?"

    n "is that Mr Big Hotshot alex booted off his throne and crying to me for forgiveness?"

    show eliza smug silent at left with move

    show emma happy at right with dissolve

    em "Ummm, what are you doing? o_0"

    show eliza smug talking

    nvl clear

    #show eliza smug talking with dissolve

    ez "basking in my Glory... Do you mind?"

    em "Your glory? Whaddaya mean? :p"

    ez "what do you think"

    em "OHH YEAHHHHH!! The midterms! WAIT... OMG!!!! YOU DID GREAT!!?"

    ez "yes, im well aware. now may i savor my victory in peace?"

    em "YOU GOT SECOND PLACE!!!!"

    show eliza neutral

    ez "..."

    ez "what"

    n "how..."
    n "all my hard work..."
    n "and number one is..."
    n "no....." 
    n "nononononono"
    n "anyone but-"

    show emma stareyed

    em "LIZA LIZA LIZAAAAA OMG OMG OMGGG!!!"

    ez "   "

    em "LOOKLOOKLOOK LOOK AT HIM DO U SEE HIM????"
    nvl clear
    ez "yes."

    n "yes. i do."

    n "enter alex. an unfortunate specimen regrettably put on this earth in what was likely a conspiracy to push my already tortured conscience to the breaking point."

    n "everything about him Pisses me the Fuck off."

    n "his hair, his glasses, his face. his glasses again"

    n "he thinks he's hot shit, the \"bees knees,\" if you will"

    n "even just the look on his face. you dont even need to hear him speak, infact, im not sure i ever have." 
    
    n "you can just tell he thinks hes on another level than everyone else around him, a nuerosis clearly in place to compensate for dehabilitating feelings of inferiority and insecurity."
    
    nvl clear

    n "a textbook case of projection."

    n "he may have gotten one up on me again, through what i can only assume was sheer luck and also spite, but after this stunt, i can assure you hes not long for life."

    n "i have a secret Emma Shaped weapon"

    n "you may think, \"wont her pathetic little crush on him throw a wrench in that plan?\""

    n "but feelings of love can easily turn to feelings of hate in equal measure. a switch trivial to flip to a puppetmaster such as myself"

    nvl clear

    show eliza smug silent

    n "i will spin a fiction about him so damning and so controversial, that his reputation will be six feet under, and emma will never forgive him"

    n "and as we all know, hell hath no fury like a woman scorned"

    n "he will never get hired by any job ever, no woman will ever speak to him again, his life will be completely over. he will be out on the street, selling sardines from a cup for the rest of his life, and i will gleefully count the days until i get to join the groups of passerbys waiting in line to spit on him"

    show eliza smug talking

    ez "oh yeah. howd it slip my mind? did you hear he-"

    nvl clear

    menu:
        "was cheating on the test?":
            jump cheat
        "confessed to katie?":
            jump confessed_to_katie
    
label cheat:
    
    show emma confused
    
    em "Huh?? But he's studying all the time?"

    ez "that was cheat preparation. he was preparing to cheat. right under our Noses"

    em "WHAAAA? Is that really true??"

    show emma confused more

    ez "yes. donot be fooled by appearances. lest you fall victim to evil conniving manipulators. like for example him"

    em "Hmmm..."

    em "I'll have to chew on that hahaha!! I gotta dip for now though, sorry! Great job by the way! Never doubted for a second!!"

    ez "farewell"

    hide emma with easeoutright

    show eliza smug silent

    n "hook line and sinker. it really is too easy for someone like me. i almost feel bad for him, or atleast i would if he didn't start it. or atleast i would if i could feel remorse also. after lying through my teeth and eviscerating the prospects of 2 potential lovers, i exit the scene feeling Nothing. because feelings arent exactly something i do"

    n "and on my way out, i cant help but overhear an exchange of words i find most intriguing"

    cl "Yeah, It's not really much of a surprise considering its him, but, well. You didn't hear it from me. But someone told me he was actually cheating!" #make this italics

    n "first of all it is definitely a surprise thats the sort of thing you would say if it was someone intelligent and not a moron like oh i dont know Me second of all checkmate"

    n "it really is just too easy"

    nvl clear

    #end scene

    #a bit later

    #eliza is sitting alone at the lunch table

    hide eliza with dissolve

    show overlay cafeteria with fade

    show eliza smug silent at center with dissolve

    n "ah, the cafeteria. the classic location for Reconnaissance. at least, if you have any sense in you"

    n "sitting alone at lunch everyday (minus the occasional visit from emma) might seem \"really sad\" and like im some sort of \"friendless loser\" as some have said, i am actually much closer to a \"really not sad friendless winner\" if you ask me. because being by myself means being by the numero uno smartest Bitch in the school no holds barred. and thats a very powerful ally to have."

    n "one perk of this arrangement is that i get to easily listen in on other peoples conversations. so i am basically a spy. which maybe i should put on my resume incase my current career path in LSSGMS (Large Scale Swindling Global Money Scamming) doesnt pan out, like for instance i am too good at it and get bored, and i end up having to work somewhere lame like the cia."
    nvl clear
    n "currently i have extracted a lot of valuable information from people using this method such as \"you are all stupid idiots who have bullcrap conversations about nothing and will go nowhere in life.\" which is something i actually found pretty interesting when i first found out about it." 
    n "today though, it's even more exciting. because now i get to see all the little insects in the school fall into my web of lies."
    n "for a bit, i listen in intently. and then..."

    cl "Do you think he's gonna get caught?? I mean cheating on an exam is one thing, but to break in and steal the answer sheet is just wild! I'd never expect a kid like him to do anything like that."
    
    nvl clear

    n "well well well"
    n "it seems my plan has taken effect. maybe a little bit Too well, if that were even possible. im not sure where breaking in and stealing the answer sheet came from, but its a welcome addition to the canon. besides, is it really \"lying\" or \"defamation\" if its something he would definitely do anyways and also he deserves it? if i consulted a hundred scholars on the subject, i suspect i would get a resounding \"nah, not really.\""

    n "nothing left to do now but monitor the situation."


    show eliza smug silent at left with move
    show emma happy at right with dissolve

    em "LIZA!!!!!"
    nvl clear
    show eliza smug talking

    ez "good evening, emma"

    em "Congrats again on placing second!!!"

    ez "i think you mean \"first\" that is assuming were talking about the non cheater ranking and if we are not i think i would like to end this conversation before i get really upset but anyways thank you"

    n "unbenownst to her, i dont feel thankful at all. not like shed ever catch me in a lie. i expunge any and all \"gratefulness\" toxins from my body once a year on thanksgiving (which i dont celebrate because i celebrate thankstaking instead.) sort of like the purge"

    em "Ohhh yeah I forgot. It's crazy!!! Can you believe that apparently he BROKE into the school to steal a bunch of stuff??? Guess he just decided to make a stop for the answer sheet as well."
    
    nvl clear
    
    ez "i can definitely believe that he has venom coursing through his veins which i have been trying to explain to you for literally like a year now but whatever i guess you learned your lesson now"

    show emma stareyed

    em "I know right!!! Isn't that cool???"

    show eliza confused

    ez "what"

    ez "no"

    show eliza neutral

    ez "stealing is basically the least cool thing there is i would challenge you to name a single thing less cool than stealing. ill wait. they teach you this in school. they teach you this in Kindergarden. do you not remember the song"

    show emma more confused

    em "Uhhhhh, no? I think i was like 5 :p"

    ez "wow"

    ez "you should listen to it again so you understand percisely the type of demon youre dealing with here"

    ez "because im not sure ill be able to protect you when push comes to shove"

    ez "im sorry"

    show emma happy

    em ":ppp I can handle myself just fine, thank you! Besides, you're making mountain out of a molehill. I dunno, to me it's just really cool! Imagine the scene!! Partners in crime Alex and Emma, on an epic bank heist!!!!"

    em  "There's a bunch of close calls along the way, but by just an inch, we manage to snag the huge diamond! Then, after we've successfully made our escape, we take off our masks and marvel at our prize. Then, he turns to me, stars in his eyes, and says the perfect words~"

    em "You know, Emma, this may be worth 300 zillion dollars, but from where im sitting, the only gem im seeing is-" 

    ez "nothing about this scenario interests me or means anything to me at all. goodbye"
    # end scene

    hide eliza with easeoutleft 

    # elizas class ends, bell rings

    show emma confused
    hide emma with easeoutright

    show overlay classroom with fade

    show eliza smug silent at center with dissolve

    cl "I really can't believe it. I always thought he was just a little nerd. But yeah, like I said. He broke into the school. And stole a bunch of stuff. From the chemistry supplies. To make drugs."
    
    n "wow. i always knew he had it in him. even though he didnt do it. which again is irrelevant to if its something he probably would do anyways. how does it feel, alex, that now people know the Real You."

    # emma enters the classroom

    play music "audio/peanutbutterIntense.ogg" fadein 2.0

    show eliza at left with move
    show emma happy at right with dissolve

    em "LIZAAAAAAAAA!!!"
    nvl clear
    ez "can you please use your Inside voice. anyways. i have heard the craziest thing just now. you may want to strap yourself in. because it is a real doozy"

    show emma stareyed

    em "I KNOW I KNOW!!! HES A METHLORD!!!!!!!!!!!!!!!!!! AAAAAAAAAAAAAAAAAAAA"

    ez "yes. isnt it terrible. to think that him of all people would be up to something so evil. actually isnt that surprising."

    show emma confused

    em "WOWOWOWOOOW and hes STILL only a junior??!? You'd have to be super smart and plugged in to some real big players to manage something like that. And can you imagine? He must be LOADED!!!!!!!!!"
    
    show emma stareyed

    ez "any marriage i can think of involving a man who steals school chemistry supplies to cook crystal meth has ended in infidelity, broken families, and many lost lives"

    show emma happy

    em "Huh???? How many of those do you know??"

    ez "only one. but it was really really really bad"

    em "Hmmmm......."

    em "AHHHH to hell with it! The heart wants what it wants!"

    ez "ok. do not say i didnt warn you"

    # hear gasps from another class

    cl "Oh my god! The cops are here! Theyre arresting him right now!"

    show eliza confused

    show emma confused

    hide emma with dissolve

    hide eliza with dissolve

    # eliza and emma go to see what happened

    show overlay hallway with fade

    # police have arrived to arrest alex, who looks extremely confused

    # emma gets between alex and the officer

    show alex neutral at right with dissolve

    show emma armsout at center with dissolve

    em "IF YOU WANT HIM YOULL HAVE TO GET THROUGH ME!!!!!"

    "Police Officer" "Ma'am, please step aside. We have a warrant for his arrest."

    hide emma with fast_out_left

    show alex arrested at center with dissolve

    # the officer lightly pushes her aside, and she doesnt really do anything

    # they cuff him and bring him to the police station

    # end scene

    # later that night

    # alex is sitting alone in his cell twiddling his thumbs

    # suddenly, emma sneaks up next to his cell

    show overlay jailcell with Fade(4, 0.2, 1)

    show alex neutral at center

    ax "..."

    em "PSSSST!!!"
    
    show alex at left with move
    show emma sad at right with dissolve
    # alex looks over. 

    ax "Huh??? What are you doing? How did you get in here??"

    show emma stareyed

    em "SHHHHH!! I'm here to bust you out!"

    ax "Youre shushing louder than I'm whispering! Also what??? You have to get out of here."

    show emma happy

    em "No... I didn't come all the way here for nothing! Come with me, we'll make our grand escape!"

    ax "Emma, I didn't do anything. Midterms end and next thing I know a bunch of armed cops bring me to the slammer in the middle of class, talking about suspicion of distribution of narcotics or something. I've never even seen alcohol for gods sake!"

    ax "They're not going to find any evidence though, obviously. So I'll probably be out by tomorrow. Now again, you should really get out of here before you get in trouble too!!"

    em "Wow! You're really a natural! I almost believed you for a second."

    ax "I'm being serious!"

    em "Oh."

    em "Ok... I guess I should really leave then. But only on one condition."

    ax "Yeah?"

    em "Once you get out, take me on a date."

    show alex love

    ax "What??? Um... Sure! But you really gotta get a move on!"

    # emma looks estatic

    em "On it!! Seeya on the outside~"

    # emma leaves

    hide emma with easeoutright

    show alex blushing at center with easeinleft

    alexinternal "...Guess things could be worse?" # you can see him blushing a bit

label confessed_to_katie:

    show emma sad at right

    show eliza smug talking at left

    em "WHAAAAAAA!!?! You have to be joking!!! T_T"

    ez "no"

    show emma crying

    em "What did she end up saying???"

    ez "i don't know. she probably started puking everywhere and dialing 9/11. i just hope they got there in time"

    show emma sad

    em "Huh??? Be serious!!"

    ez "ok well i dont really know. she may not have given him an answer. the proposition is so laughable that i am not sure she really needs to"

    em "You are such an ASS you know that right? My heart is in a million pieces now!!! And you're *really* not helping!!!!!"

    ez "ok i am sorry." 
    
    ez "i think you will be ok though because love is just like Chemicals and emotions and other things that are fake and we wouldnt think about anymore if we had any value as a species and also sorry i know youre not gonna wanna hear it but he just really sucks anyways im telling you you dodged a bullet if anything"

    em "You. Are. IMPOSSIBLE!! I'm leaving!"

    ez "ok goodbye"

    hide emma with easeoutright

    show eliza smug silent

    hide eliza with dissolve

    n "the scene has been set"

    nvl clear

    # end scene

    # a few days later

    # emma and eliza at the end of a class, bell rings

    n "A few days later..."

    show overlay classroom with fade
    nvl clear
    show eliza smug silent at left with dissolve
    show emma confused at right with easeinright

    em "Hey, Liza. Did you ever hear more about Alex and Katie? T-T"

    show eliza confused

    ez "no. did you?"

    show emma more confused

    em "Well... Not really. I haven't even seen her since, well... Y'know."

    cl "Oh! I heard shes ditching class now cuz she was so grossed out by that Alex kid asking her out. Poor girl, haha!"

    show eliza smug silent

    show emma happy

    em "Poor??? UGGGHHH! What *I'd* give to be as \"\"\"poor\"\"\" as her :p"

    hide emma with easeoutright

    n "even when the universe conspires to Ruin my entire life for no reason, just as often the stars align to shield me from harm like a guardian angel. my divine protectors have arranged the perfect coincidence. am i Supposed to thank them? as if i needed help getting out of such a trivial bind"

    hide eliza with dissolve

    nvl clear

    # end scene

    n "*eliza sits in an empty classroom*"

    show eliza neutral at center with dissolve

    n "it seems my little problem will take care of itself from here. now all thats left to do is plan out my next offensive. with many textbooks. and Flash Cards. it has been dubbed operation \"Dont Also Lose On The Finals,\" and its stationed to be potentially one of the Deadliest events in human history"

    nvl clear

    # alex comes in

    show eliza confused

    show alex tongue at right with easeinright

    n "...perhaps besides what im about to do right now. Forgive me in advance"

    # I HAVE A RLY COOL IDEA FOR A CG HERE

    nvl clear

    show eliza smug talking

    ez "greetings, alex."

    ax "Uhhm... Hi? How are you doing?"

    ez "i trust today is finding you well?"

    ax "Yeah! I wasn't expecting to get the top score. You did crazy as well! You should feel proud."

    ez "let us just \"cut the crap\" and skip the Niceties. because we both know very well the game that we are playing here, no?"
    show alex neutral
    ax "Uhhhhh... I *don't* think I do? Sorry, but did I like do something to upset you? My bad if so."

    ez "feigning ignorance. a possibility i already calculated far before you even barged into my vicinity. but you will have to think Bigger and Better if you want to wriggle your way out of this conundrum like the little worm you are. because, dear alex, your days are numbered"

    ax "Huh??? Are you threatening me?????"

    ez "no. im actually just Warning you. easy mistake. i dont know if you got the memo yet but rumor has it you asked out katie, and she got so creeped out she had to go to the hospital or something. and now shes skipping school to avoid you"

    ax "That's not true!! That never happened! I've only spoken to her like twice!"

    ez "now now. dont shoot the messenger. im just here to deliver news that some other person made up."

    ez "anyways, how are you planning to spend your final days as an integrated member of society?"

    ax "Ok, well. I mean it sucks that people believe fake embarassing stuff about me now. But I think you're kind of overblowing it. I mean I'll live, its not the end of the world or anything."

    ez "it is. for you. it is so embarassing that it is hilarious that you have failed to figure this out. i have not figured out how to laugh properly yet. because i have been too busy. but if i had, you would see that i am just absolutely dying right now. your future has been. \"put in a pack.\" as the cool kids might say."

    show alex neutral

    ax "How the heck could this ruin my entire future?"

    ez "you really dont know?"

    ax "No!"

    ez "wow. you really are quite dense. let me dumb it down to your level. emma like alex. emma think alex like other girl. emma go BIG angry and ruin alex life. capisce?"

    show alex blushing

    ax "Emma likes me??"

    ez "huh"

    ez "wow you really are an idiot like i already knew that but jesus"

    ez "you seriously didnt know?"

    ax "No??"

    ez "she only ever talks about you and like very loudly she actually Very Loudly shouts about you in the hall not even all that far away from you a lot of the time. how did you never notice this"

    ax "I don't know?? I mean I heard stuff like that a few times I guess but I didn't really think that hard about it. I honestly assumed maybe she was just making fun of me or something. I mean, she's like, WAY out of my league."

    show alex neutral
    
    ax "Ok ok also, why do you think she would try to ruin my reputation cuz of any of this also? Like why do you think she even has the ability to completely destroy my future like you're saying?"

    ez "hmmm oh i dont know perhaps because she Does. you see, she has connections everywhere. and whatever she wants, its safe to assume, she gets."

    ax "Ok, so like, is she in the mob??? What are you implying?"

    ez "no. but she has allies in this school everywhere you look"

    ax "Like, friends????"

    ez "in a manner of speaking, yes"

    ax "Do you think she's going to sic them all on me over this, and then like, what, they're all just gonna conspire together to ruin me?"

    ez "yes. percisely. how did it take you this long to connect the dots"

    ax "What??? That doesn't even make sense."

    ax "I mean she isn't even like. I mean, I don't know doesn't like she just have a pretty normal amount of friends, maybe a little more? And half of them are in the Zodiac club, so not really the scariest girls I've seen."

    ez "first of all. i would not underestimate the zodiac club. for your own safety. because, i will let you in on a little secret. despite what they told the teachers, it's not *really* about zodiac signs. do with that what you will"

    ez "second of all. ok lets say she only has what like 30 friends. if 30 people all come together and decide to ambush you and beat you to death until youre nothing but a bloody pulp, could you give me a rough estimate on the odds of you making it out alive?"

    ax "Do you seriously think she would or is even capable of doing that?"

    ez "potentially. that's why it's best to stay on her good side. like I do. because you dont want to test her and find out"

    ax "Ok, Whatever. Let's say you're right. Is there any reason I wouldn't just go up to her and clear things up?"

    ez "   "

    ez "yes because that would be a terrible idea. it would only make your current predicament much, much worse."

    ax "And how do you figure that?"

    ez "sorry. you will have to ask me again later. which you should. because i am telling you, i am really your last chance at survival"

    ax "Ok, cool, whatever that means. Good talk, byebye now."

    # end scene
    hide alex with dissolve
    hide eliza with dissolve
    
    nvl clear
    show overlay cafeteria with fade
    n "*eliza sits alone at the lunchroom*"

    
    show eliza neutral at left with dissolve

    n "tch!! he thinks he's just gonna squirm on out of this mess. it's true, he could completely foil my plans. and despite my best efforts, it seems he does understand the move he now needs to make. but, there still is a line of attack. he doesn't know where emma is at most or maybe any given times. there's still time to dig his grave. my only move now is to Escalate, as soon as possible"

    n "think, eliza, think!"

    cl "Honestly, I think I feel the most for her mom. It's never gonna be the same around here."

    cl "I just never thought of what it'd feel like to find out someone you knew was killed. It doesn't even feel real."

    cl "Is he here today??? I hope I get to see that little four eyed monster get cuffed up in front of everybody!"

    n "yes..."

    show eliza smug silent
    n "thats it..."

    n "the monster inside him has finally been revealed to the world"

    n "and all i have to do now, is accelerate his demise"
    nvl clear

    n "*eliza stands atop her lunchtable*"
    
    show eliza at center with move

    show eliza smug talking
    nvl clear
    ez "ATTENTION!! if you care about bringing justice for katie, then i suggest you listen closely"

    ez "for too long, this wolf in sheeps clothing has been allowed to walk among us"

    ez "as for how long he was planning this, no one may ever know"

    ez "this may not be the first time, but what we can say for certain, is that if immediate action is not taken, it will not be the last"

    ez "you may think hes gone insane, but i promise, he will kill again!"

    # cafeteria gasps

    cl "GASP!"

    ez "we all know who im talking about, but theres something no one else has quite pieced together yet. you see, alex has a secret identity. he is also known to many even outside this school"

    ez "as the Zodiac Killer. now why do i say that? becau-"

    
    # sfx of fangirl shrieks

    n "*all the zodiac club girls start going crazy*"

    ez "   "

    show eliza confused at left with move

    ez "what is happening exactly"

    # emma comes up to her

    show emma confused at right with easeinright

    em "LIZALIZALIZALIZALIZALIZAAAAAAAAAAAAAAAA!!!!"

    em "IS IT TRUE????!? ISITTRUEISITRUEISITRUE?!?!?!?@!!"
    show eliza neutral 
    ez "um"
    
    ez "yes"
    show eliza smug talking
    ez "its terrible. and he needs to be locked up. before he claims more lives. this town will never be the same"

    ez "why do you sound so Excited"
    show emma stareyed
    em "ARE YOU CRAZY??? I'M THE ONE THAT FOUNDED THE ZODIAC CLUB YOU BIG DUMMY!"

    ez "what"

    ez "shouldnt you guys of all people be tackling him to the ground and beating him with batons then"
    show emma happy  
    em "What exactly do you think the zodiac club is??"

    ez "uhh"

    ez "like a taskforce"

    ez "or something"

    ez "why arent you trying to capture him. why are you just Standing there"
    show emma stareyed
    em "CUZ THE ZODIAC KILLER IS THE DREAMIEST MOST PERFECT GUY EVER!!!! AND HES BEEN MY CRUSH ALL ALONG!!!!!!! AAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    show eliza confused
    ez "what"
    show eliza smug talking
    ez "ok maybe trying to make sense out of anything any of you people think or do has been a complete waste of time and i should give up on being a manipulator and pick up knitting or something"
    
    ez "it was fun while it lasted. but now i am so bored. so i will be leaving now. good bye"
    show emma happy
    em "SEEYA!!!~"
    hide emma with easeoutright
    # end scene
    hide eliza with dissolve
    show overlay hallway
    
    nvl clear
    n "*alex opens his locker to find it stuffed with love letters*"

    show alex tongue at center with dissolve
    # he looks overwhelmed 

    # he sees emma pass by and calls out to her

    ax "Oh! Hey, uh, Emma!"

    show alex blushing
    show alex at left with move
    show emma at right with easeinright
    show emma happy 

    ax "Could we maybe talk? Um... alone? If that's not too weird or anything?"

    em "OF COURSE!!!"

    hide alex dissolve
    hide emma disolve
    show overlay classroom
    show alex blushing at left
    show emma stareyed at right

    # they enter the empty classroom

    em "What's going on??? :3c"

    show emma confused

    ax "Ok, well... God, this is all so weird. Basically, Eliza told me a lot of crazy stuff. And I thought she was out of her mind. But after all the things that've been happening, I don't really know for sure what's real and what's not anymore."
    show emma stareyed
    ax "So I'm sorry if this is awkward, but she told me you'd be upset because people think I asked out Katie, well apparently people think I killed Katie and I'm like this famous serial killer or something. But basically, none of that is true. It's all just dumb rumors. Are we good?"
    show emma sad
    em "Really???"

    ax "Why do you look so dissapointed??"

    em "Sorry!! I just uhh, get really excited about dumb stuff. I don't know!"

    ax "It's fine, I guess. But no, sorry if you were expecting something else, but the truth is I'm just not really that interesting of a person."

    show emma happy

    em "Don't say that!! I'm sure there's loads of interesting things about you!!"

    show alex tongue

    ax "Oh yeah? Name one :p"
    show alex neutral 

    em "Ummm, wellllll. I just don't know you that well!!! But I'm sure if I did, you'd have tons of cool stories and all that kinda stuff."
    show alex blushing
    ax "Would you uhh... Like to, get to know me better?..."
    
    em "I would!!"

    ax "Then, if it's ok with you, I'd like to get to know you better too."
    show emma stareyed
    em "So its a date!?!???!"

    ax "Huh?? Oh.. Um, sure!!"

    em "REALLY???!?!?"
    show alex love
    ax "Yes really. You're super pretty and I never even considered that you'd give me the time of day."
    
    em "WOWOWOWOOWWW~ You really mean that??"

    ax "Um, yes."
    show emma confused
    em "Actually wait, I do have one question."
    show emma confused more
    em "You saw all the love letters in your locker, half the girls in our grade would date you in a heartbeat. So um... I guess I'm just curious as to why you'd pick me specifically?"
    show alex blushing
    ax "Well I mean. I don't know..."

    ax "They don't really want to date me. They want to date the zodiac killer. And I don't really feel like I could be a good zodiac killer."
    show emma happy
    em "Well I like you, serial murderer or not!!!"
    show alex neutral
    ax "I don't think you should still like me even if I was killing people, but still, thank you!!"
    ax "Anyways, we should both probably get going. I'll see you around?"
    em "Yep!!! Buh-bye~"
return
