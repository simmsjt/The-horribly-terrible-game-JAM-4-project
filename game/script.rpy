# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
define alien = Character("Alien", color="#c8c8ff", callback=text_sounds)
#define ezn = Character("Eliza", kind=nvl, color="#c8c8ff",cb_name="Eliza",callback=text_sounds)
define n = Character(None, kind=nvl, callback=text_sounds)
define ez = Character("Eliza", color="#c8c8ff",cb_name="Eliza",callback=text_sounds)
define em = Character("Emma", color="#c8c8ff",cb_name="Emma",callback=text_sounds)
define a = Character("Alex", color="#c8c8ff",cb_name="Alex",callback=text_sounds)
define d = Character("Doug", color="#c8c8ff",cb_name="Doug",callback=text_sounds)
image eliza = Placeholder("Eliza")
image emma = Placeholder("Emma")
image alex = Placeholder("Alex")
image doug = Placeholder("Doug")

# The game starts here.
label start:

    scene bg notebook

    n "greetings. my name is Eliza. "
    
    show eliza neutral
    with dissolve

    n "i have never had a friend, and i never plan to."

    n "every \"conversation\" i have ever had exists as a Permanent stain on my very being."

    n "sometimes i wonder if the reason no one talks to me is not infact due to me being a Stone Fucking cold lone wolf but because others can see underneath, into the core rottenness of my soul and my internal mind palace."

    n "but every single time, i rest assured that this is not the case. because it would be impossible, as i am a Master Manipulator."

    n "exhibit a \"Emma\""

    n "the connection me and the \"emma\" human share may appear to bumbling baffoons such as her and any outside observers as something resembling the social cancer known as \"friendship,\" but this is just one out of many simple ruses in my arsenal."

    n "you see, unbenownst to her or anyone else, to me she is something More than a friend, she is my \"Mental Subject.\" in other words, my pawn."

    n "it all started with on a mere whim. i, for whatever godforsaken reason, probably pity, decided to help her out with some homework."

    n "this decision would eventually prove to have a much higher Return On Investment than initially anticipated, as one day, unprompted, she came up to me and returned the favor. free of charge. and i thought to myself, \"wow, is this girl a sucker or what?\""

    n "so i decided to help her again, to see if shed fall for it a second time. lo and behold, she did. "

    n "with every ring of pavlovs bell, she ran tail-wagging straight to her food bowl with the biggest stupidest grin on her face, somehow completely oblivious to the fact that i was taking her for a ride."

    n "and as this went on, she seemed to have developed some sort of odd affinity for me. i couldnt explain it myself, but thats just how the cookie crumbled."

    n "fine by me, because shes friends with the entire grade and could therefore Ruin anyone she so desires with a snap of her finger. an ability that now basically belongs to me by extension"

    n "thats how i ended up in a friendship-adjacent situation, despite my best efforts."

    n "but enough about that, as far more important things are at hand."

    n "today is the day the midterm results come in, and the fruits of my labor are finally within my grasp."

    n "because i came in first."

    n "i don't even need to look at the board."

    n "i could just close my eyes."

    n "infact, i think i will do just that. because i am just so sure of myself and would never be Afraid to look at outcomes i possess 100\% steel reinforced confidence in or anything like that"

    n "thats it!"

    n "i can see it so clearly, inside my own mind."

    n "its so beautiful!"

    n "and whats that? i think i hear something?"

    n "is that Mr Big Hotshot alex booted off his throne and crying to me for forgiveness?"

    show eliza neutral at left
    with move

    show emma inquisitive at right
    with dissolve

    em "Ummm, what are you doing? o_0"

    ez "basking in my Glory... Do you mind?"

    em "Your glory? Whaddaya mean? :p"

    ez "what do you think"

    em "OHH YEAHHHHH!! The midterms! WAIT... OMG!!!! YOU DID GREAT!!?"

    ez "yes, im well aware. now may i savor my victory in peace?"

    em "YOU GOT SECOND PLACE!!!!"

    ez "..."

    ez "what"

    n "how..."
    n "all my hard work..."
    n "and number one is..."
    n "no....." 
    n "nononononono"
    n "anyone but-"

    em "LIZA LIZA LIZAAAAA OMG OMG OMGGG!!!"

    ez "   "

    em "LOOKLOOKLOOK LOOK AT HIM DO U SEE HIM????"
    nvl clear
    n "yes."

    n "yes. i do."

    n "enter alex. an unfortunate specimen regrettably put on this earth in what was likely a conspiracy to push my already tortured conscience to the breaking point."

    n "everything about him Pisses me the Fuck off."

    n "his hair, his glasses, his face. his glasses again"

    n "he thinks he's hot shit, the \"bees knees,\" if you will"

    n "even just the look on his face. you dont even need to hear him speak, infact, im not sure i ever have. you can just tell he thinks hes on another level than everyone else around him, a nuerosis clearly in place to compensate for dehabilitating feelings of inferiority and insecurity."

    n "a textbook case of projection."

    n "he may have gotten one up on me again, through what i can only assume was sheer luck and also spite, but after this stunt, i can assure you hes not long for life."

    n "i have a secret Emma Shaped weapon"

    n "you may think, \"wont her pathetic little crush on him throw a wrench in that plan?\""

    n "but feelings of love can easily turn to feelings of hate in equal measure. a switch trivial to flip to a puppetmaster such as myself"

    n "i will spin a fiction about him so damning and so controversial, that his reputation will be six feet under, and emma will never forgive him"

    n "and as we all know, hell hath no fury like a woman scorned"

    n "he will never get hired by any job ever, no woman will ever speak to him again, his life will be completely over. he will be out on the street, selling sardines from a cup for the rest of his life, and i will gleefully count the days until i get to join the groups of passerbys waiting in line to spit on him"

    ez "oh yeah. howd it slip my mind? did you hear he-"

    menu:
        "was cheating on the test?":
            return
        "confessed to katie?":
            return

    return
