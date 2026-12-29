define a = Character("Anko")

label start:
    play music ["audio/audio1.mp3", "audio/audio2.mp3"] if_changed
    scene bg1 
    show cat sad at center
    a "I'm sooooo hungry..."
    show cat ow at center
    a "I've been wandering around Osaka for hours, and my paws are sore..."
    show cat neutral at center
    a "I'm craving something nuanced -- crispy and sweet. Can you help me find it?"

    menu:
        "Yes":
            show cat happy at center
            a "rettsugō!!"

        "No":
            show cat angry at center
            a "I could smell you were a killjoy..."
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
                    return
label food_choice:
    show cat neutral at center
    a "hmm...idk where to go; sushi, boba or taiyaki?"
    menu:
        "Sushi":
            jump sushi_scene

        "Boba":
            jump boba_scene

        "Taiyaki":
            jump taiyaki_scene

        "What's the difference?":
            show cat neutral at center
            a "Sushi is rice and fish wrapped in seaweed (its a savory roll). Boba's a sweet drink with chewy tapioca balls. Taiyaki is a fish-shaped cake (a waffle outside, cake inside) filled with sweet fillings!"
            a "So...what will it be?"
            
label food_choice_again:
    menu:
        "Sushi":
            jump sushi_scene

        "Boba":
            jump boba_scene

        "Taiyaki":
            jump taiyaki_scene

label sushi_scene:
    scene sushi shop
    show cat happy at center
    a "here we are!!"
    a "it looks so aesthetic"
    show cat panicked at center
    a "wait...AM I ALLERGIC TO FISH?!"
    menu:
        "Yes":
            show cat sad at center
            a "I'm starving..."
            a "I'm surrounded by food I can never eat..."
            show cat cry at center
            a "I knew you were fishy from the beginning..."
            a "stinky little fish..."
            a "go swim in my ocean of tears!"
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
                    return
        "No":
            show cat happy at center
            a "phew! that's a relief. I knew I could count on you!"

    a "Now...I have no idea what to order!"
    menu:
        "Sashimi":
            show cat sashimi at center
            a "ooo it looks so simple yet elegant! I can feel its awesomeness radiating as I hold it"
            a "here it goes -- time to try it!!"
            a "..."
            show cat happy at center
            a "it's chewy, not crunchy. there's also zero sugar in this..."
            show cat sad at center
            a "it's good, but not what I was looking for..."
            show cat panicked at center
            a "wait...is it kinda hot in here?"
            a "I feel really itchy..."
            a "I think...I am..."
            show cat allergic1 at center
            a "alergic to fish..."
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
                    return
            
            
        "Nigiri":
            show cat nigiri at center
            a "wow -- it's my little bundle of sushi joy (conveniently near my mouth...waiting)"
            a "..."
            show cat happy at center
            a "it's delicious..."
            show cat sad at center
            a "but...it's chewy and crumbles in my mouth -- def not crunchy. It's not sweet at all..."
            a "it's good, but not what I was looking for..."
            show cat panicked at center
            a "wait...is it kinda hot in here?"
            a "I feel really itchy..."
            a "I think...I am..."
            show cat allergic1 at center
            a "alergic to fish..."
            scene gameover
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
                    return
        "Maki":
            show cat maki at center
            a "A ROLL A ROLL A ROLL. so convienient to hold!!"
            a "time to eat it (in one big bite)"
            a "..."
            show cat happy at center
            a "..."
            show cat sad at center
            a "mmm...it's sooo yummy..."
            show cat sad at center
            a "but doesn't satisfy my cravings at all. seaweed, rice, and fish are not sweet together."
            a "it's good, but not craving-satisfying"
            show cat panicked at center
            a "wait...is it kinda hot in here?"
            a "I feel really itchy..."
            a "I think...I am..."
            show cat allergic1 at center
            a "alergic to fish..."
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
                    return
    return

label boba_scene:
    scene boba shop:
        size (1920, 1080)

    show cat happy at center
    a "here we are!!"
    a "the coolest thing about boba is that it functions as a drink AND snack!!"
    a "there are soooo many flavors too..."
    a "AHHHH I CAN'T PICK"
    a "will you help me pick one?"
    menu:
        "No":
            show cat sad at center
            a "okay fine I guess I'll just pick one myself"
            $ chosen_boba = renpy.random.choice(["brown_sugar", "taro", "rose_lychee"])
            jump expression chosen_boba

        "Yes":
            a "yayayay -- thank you!!"
            menu:
                "Brown Sugar Boba":
                    jump brown_sugar
                "Taro Boba":
                    jump taro
                "Rose and Lychee Boba":
                    jump rose_lychee
    return

label taiyaki_scene:
    scene taiyaki shop:
        size (1920, 1080)
    show cat happy at center
    a "here we are!!"
    a "everything honestly looks too good to eat..."
    show cat panicked at center
    a "Is this fish too good for me?"
    menu:
        "C'mon you're literally hungry":
            show cat happy at center
            a "good point...TIME TO ORDER!!"
            menu:
                "Taiyaki + Chocolate Filling":
                    jump chocolate_scene
                "Taiyaki + Custard Filling":
                    jump custard_scene
                "Taiyaki + Red Bean Filling":
                    jump red_bean_scene
        "Obviously, you're a subpar creature that bows down to fish (even baked ones)":
            show cat angry at center
            a "I'M the subpar creature?"
            a "at least I'm not bald every place but the top of my head"
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like a bald little human?":
                    return
    

    return

label brown_sugar:
    scene boba shop:
        size (1920, 1080)
    show cat happy at center
    a "oookay my order's coming soon!!"
    a "GAH I CAN'T WAIT TO TRY IT..."
    show cat panicked at center
    a "What if I don't like it...?"
    a "are you sure I'll like it?"
    menu:
        "Yes, quit worrying":
            show cat happy at center
            a "Good point!! I'm sure you have great taste"
        "I dunno, it's your tastebuds":
            show cat neutral at center
            a "I guess, yeah."
            a "I just get really nervous when trying new stuff at new places"
        "Nope, not anymore":
            show cat angry at center
            a "GEE THANKS"
            a "You know what? I'm not EVEN GONNA TRY IT."
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like a meanie?":
                    return
    show cat happy at center
    a "YAY ITS HERE"
    show cat bss at center
    a "..."
    show cat thinking at center
    a "sweet, chewy and a satisfying aftertaste. I suppose the tea taste caught me off guard..."
    a "I mean its sweet, yeah"
    show cat sad at center
    a "but it's not crunchy at all..."
    a "I suppose this will do for now..."
    scene gameover1
    menu:
        "Retry?":
            jump start
        "Quit":
            return


label taro:
    scene boba shop:
        size (1920, 1080)
    show cat happy at center
    a "omgggg my order's about to come..."
    a "I CAN'T STAND WAITING"
    show cat panicked at center
    a "But..."
    a "what if I don't like it...?"
    a "are you sure I'll like it?"
    menu:
        "Yes, quit worrying":
            show cat happy at center
            a "hopefully...you look like someone with taste"
        "I dunno, it's your tastebuds":
            show cat neutral at center
            a "yeah..."
            a "the purple is REALLY throwing me off"
        "Nope, you're too weak to understand peak":
            show cat angry at center
            a "$%&*#@!"
            a "I REFUSE TO TRY IT."
            a "I knew you were ridden with fleas"
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like the meanie you are?":
                    return
    show cat happy at center
    a "AHHHHH ITS HERE"
    show cat taro at center
    a "..."
    show cat thinking at center
    a "sweet, earhty, chewy and not too strong. I might actually enjoy this..."
    a "I suppose this matches my cravings for sugar"
    show cat sad at center
    a "but it's not crunchy at all..."
    a "my cravings say mediocre at best"
    scene gameover1
    menu:
        "Retry?":
            jump start
        "Quit":
            return

label rose_lychee:
    scene boba shop:
        size (1920, 1080)
    show cat happy at center
    a "wowowowowowow my order's coming soon"
    a "I love lychee..."
    a "and rose..."
    a "but..."
    show cat panicked at center
    a "What if I don't like them together in a drink?"
    a "are you sure I'll like this?"
    menu:
        "Yes, of course!":
            show cat happy at center
            a "Good point!! I'm sure you have great taste"
        "I dunno, it's your taste.":
            show cat neutral at center
            a "I guess, yeah."
            a "I just get really nervous when trying new stuff at new places"
        "Nah you're too basic for this":
            show cat angry at center
            a "I'M the basic one?"
            a "YOUR ABOUT AS INTERESTING AS A DIGESTED RAISIN BAKING IN THE SUN"
            a "AND EVEN THAT IS TOO INTERESTING FOR YOU"
            a "I can't believe I humored you this whole time...and you know what?"
            a "I don't want boba anymore."
            scene gameover1
            menu:
                "Retry?":
                    jump start
                "Quit like a vomited raisin?":
                    return
    show cat happy at center
    a "IT. IS. HERE"
    show cat rs at center
    a "..."
    show cat thinking at center
    a "This might just be my new favorite boba..."
    a "It's not too sweet, has such good notes and flavors...and the pearls cut right through to provide extra sweetness"
    a "it's got the sugar covered..."
    show cat sad at center
    a "but it's not crunchy at all..."
    a "It was peak, but not peak enough for my cravings."
    scene gameover1
    menu:
        "Retry?":
            jump start
        "Quit":
            return
            
label chocolate_scene:
    scene taiyaki shop:
        size (1920, 1080)
    show cat tc at center
    a "I am holding greatness in my hands, aren't I?"
    menu:
        "Yes":
            a "I literally can feel its awesomeness radiating..."
        "No":
            show cat sad at center
            a "I guess bro...I 'spose I'll just eat it and get it over with...nahhh I won't let YOU spoil my mood (I'm still excited)"
    show cat tc at center
    a "AHHH I'M TRYING IT NOWWWWW"
    a "..."
    show cat yippe at center
    a "..."
    a "this is genuine joy in a single bite..."
    a "this is EVERYTHING my cravings ever wanted"
    a "crunchy..."
    a "crispy..."
    a "sweet...and delicious"
    a "thank you, for this experience"
    scene gameover
    menu:
        "Retry for another ending?":
            jump start
        "Main Menu":
            return

label custard_scene:
    scene taiyaki shop:
        size (1920, 1080)
    show cat tcu at center
    a "This is the most gorgeous-est taiyaki ever, right?"
    menu:
        "Absolutely":
            a "I literally can feel its awesomeness radiating..."
        "Bruh it's a fried fish waffle its not that deep. Also goureous-est isn't a word.":
            show cat sad at center
            a "I guess bro...but I'm not letting YOU spoil my mood. I'm still excited to try this and I know deep in my heart gorgeousest IS a word (it's just not been accepted by you mortals yet)"
    show cat tcu at center
    a "SO...HERE IT GOESSSS"
    a "..."
    show cat yippe at center
    a "..."
    a "this is pure joy in a single bite..."
    a "this is EVERYTHING my cravings ever needed today"
    a "crunchy..."
    a "crispy..."
    a "sweet...and delicious"
    a "thank you, for this gorgeousestestestestset experience"
    scene gameover
    menu:
        "Retry for another ending?":
            jump start
        "Main Menu":
            return

label red_bean_scene:
    scene taiyaki shop:
        size (1920, 1080)
    show cat tb at center
    a "This is pure bliss in a bite, right? This moment was meant to be!"
    menu:
        "Yes":
            a "My heart is pounding as I await this delicacy"
        "It's not that deep, also it's more than one bite, little buddy":
            show cat sad at center
            a "I guess bro...I'm not THAT little btw I'm big enough to leave tooth marks in your flimsy human skin. Also yes it IS that deep -- this is an incredible taiyaki and I'm not letting you spoil it >:))"
    show cat tb at center
    a "TIME FOR AN EXPERIENCE OF A LIFETIME"
    a "..."
    show cat yippe at center
    a "..."
    a "this is every universe converging into a moment that is a singularity of its kind"
    a "nothing else beats this -- it is the pinaccle of its kind"
    a "crunchy..."
    a "crispy..."
    a "sweet...and delicious...and wholesome"
    a "thank you, for this experience"
    a "you picked the perfect choice"
    a "after all, anko means red bean."
    scene gameover
    menu:
        "Retry for another ending?":
            jump start
        "Main Menu":
            return

    return
