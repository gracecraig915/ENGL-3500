# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define s = Character("Me")
define j = Character("Jackie Apple")
define o = Character ("Oren J")

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg 2391021.jpg

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show Sean Angry

    "The basket suddenly trembles and I find myself slipping, falling over the edge and plumeting towards the ground below"
    
    s "Ugh"
    
    "A cloud of dust plumes up around me as I slam into the ground. 

    "Prone in the dust, I listen as the farmers' steps grow fainter, carrying away the basket and only life I've ever know."

    "I am stuck by the realiztion that I must act now or lose my life forever."

    menu
        "Picking myself up, I decide to..."

        "Chase the farmer"

            jump chase
        "Take in the scenery"
           
            jump scenery

label chase:
    scene bg ov64_42qw_210409.jpg
    
    Show Sean Neutral

    "Shaking off the aches of my fall, I begin to run after them, my small legs pumping in an attempt to match the farmers brisk gait."

    "My breath quickly becomes heavy, my stride slowing while the farmer never seems to tire."

   menu
        "As the distance between the farmer and I widens, I consider what I should do next..."

        "Continue the chase"
            jump to nap
        "Return to the barnyard"
            jump to retrace

label nap:
    scene bg ov64_42qw_210409.jpg
    
    Show Sean Neutral
    
    "Ignoring the burning pain that now plauge my legs, I continue to chase the farmer."

            "Soon, my legs begin to shake and it become harder and harder to force myself onward."

            "As my final remnant of engery burns away, I stumble to a stop, falling to my knees with exasution."

            "Catching my breath, I look up and take in the scenery around me."

            "Tall grass surrounds me on every side. I cannot even catch a glimpse of the berry patch and barn I've known all my life. The farmer is long gone."

            "A fresh wave of grief and exaustion wash over me as I stump the rest of the way onto the ground."

            Show Sean Sleepy

            s "Just a short nap... just a short nap and I wi-"

            return

label retrace:

    scene bg 2391021.jpg

    show Sean Neutral
    
    "Downcast, I slowly retrace my steps to the barnyard."

    "Time passes slowly as I wade through the tall grasses surrounding me on every side."

    "The path I made in my frantic chase is long gone, and I wander off course several times before stummbling back into the barnyard."
    
    jump scenery

label scenery:
    
    scene bg 2391021.jpg

    show Sean Neutral

    "I look out into the barnyard with fresh eyes, taking in the array of new sighs and smells."

    "It is my world, the one I had viewed everyday from my spot in the berry patch."

    "Yet, from this perspective, it is something new. Something unexplored."

    jump friend

label friend
    Scene bg 2391021.jpg

    Show Oren J
    o "Hello, there!"

    "The voice startles me from my musings, and I take a moment before meeting the eyes of the person who has approached me."

    s "Wh- who are you?"

    o "My name is Oren J, but you can just call me Oren. And who might you be?"

    s "Sean Berry. Pleased to meet you."

    o "Orange ya?"

    "Silence streches between us as a grin cements itself on Oren's face."

    "He blinks slowly, as if expecting something."

    "I remain silent, the weight of the day crushing any inclination to amuse him."

    "The grin finally slips from his face as he clears his throat."

    o "Well... that one's usually a crowd pleaser."

    o "Anyway, I saw that fall you took earlier. Are you okay?"

    s "I'm fine, just a little bruised."

    "The aches spreading throughout my body tell me that I am more than just a bruised, but this stranger doesn't need to know that."

    o "Well, if you're feeling up to it, you should join us tonight."

    s "Join you? Join you where?"

    o "At the Berry Ball, of course! It's only the biggest night on the farm."

    o "Will you come?"

    menu
        s "I think I will..."

        "attend the Berry Ball."
        
        jump BerryBall

        "return to the berry patch."
        jump Home

label Home
    Scene bg 2391021.jpg
    
    show Oren J

    "Oren tries to hide his unmistakable look of disapointment with a weak smile."
    
    o "That's alright, friend. There's always next year!"

    "Oren glaces back towards the barn that is suddenly bustling with activity."

    o "Well, I have to go now. Take care of yourself!"

    "With a wave of his hand, Oren turns and runs back to the barn."

    "Pulling myself together, I turn towards the berry patch."

    "My legs move slowly as I walk towards what used to be my home and is now merely a tangle of vines."

    "I shuffle my feet through the vines until I have amassed a small, cushy bed, and sink down into it."

    s "I'll deal with everything tomorrow."

    show Sean Sleepy

    "With a last, mounful sigh, I allow the exaustion of the day to wash over me and drift off to sleep."

    return
label BerryBall
    Scene bg 2391021.jpg
    
    show Oren J
    
    "Oren jumps up and down, clapping his hands together."

    o "Oh, we'll have the best time!"

    o "Let's go, the Berry Ball will be starting soon."

    "Oren grabs my hand, pulling me toward the barn."

    jump Barn

label Barn
    Scene bg 41Z_2106.w008.n001.5A.p20.5.jpg

    "Inside the barn is fully decorated and filled with every fruit imaginable."

    "A steady beat of music fills the air, pulling fruits onto the dance floor at the center of the room."

    "The music washes over me, easing some of the weariness of the day."

    "I am so transfixed by the ball before me, that I hardly notice as my foot begins to tap along to the music."

    "Taking notice, Oren grabs my hand."

    show Oren J

    o "Come one, Sean, let's dance!"

    "I allow myself to be pulled along into the throng of fruit."

    "Before I know it, I'm dancing along, carried along by the music and hum of energy that bubbles up from the crowd."

    "As the night goes on, I am struck by the realization that I would never have known such fun had I not fallen from my basket."

    "I suppose everything happens for a reason."

    return


