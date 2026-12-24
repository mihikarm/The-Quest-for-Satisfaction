define a = Character("Anko")

label start:
    scene bg1 
    show cat sad at center
    a "I'm sooooo hungry..."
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
            scene gameover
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
    a "oooo sushi!! it looks so aesthetic"
    show cat panicked at center
    a "wait...AM I ALLERGIC TO FISH?!"
    menu:
        "Yes":
            show cat sad at center
            a "I'm starving..."
            a "I'm surrounded by food I can never eat..."
            show cat angry at center
            a "I knew you were fishy from the beginning..."
            scene gameover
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
            a "ooo it looks so simple yet elegant!"
            show cat sashimi at center
            a "..."
            show cat sad at center
            a "but...it's chewy, not crunchy. there's also zero sugar in this..."
            a "it's good, but not what I was looking for..."
            show cat panicked at center
            a "wait...is it kinda hot in here?"
            a "I feel really itchy..."
            show cat allergic1 at center
            a "I think...I was...alergic to fish..."
            scene gameover
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
                    return
            
            
        "Nigiri":
            a "look at the contrast with the white rice and fish -- it's gorgeous!"
            show cat nigiri at center
            a "..."
            show cat sad at center
            a "it's delicious but...it's chewy and crumbles in my mouth -- def not crunchy. It's not sweet at all..."
            a "it's good, but not what I was looking for..."
            show cat panicked at center
            a "wait...is it kinda hot in here?"
            a "I feel really itchy..."
            show cat allergic1 at center
            a "I think...I was...alergic to fish..."
            scene gameover
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
                    return
        "Maki":
            a "look at the contrast with the white rice and fish -- it's gorgeous!"
            show cat maki at center
            a "..."
            show cat sad at center
            a "it's sooo yummy but doesn't satisfy my cravings at all. seaweed, rice, and fish are not sweet together."
            a "it's good, but not craving-satisfying"
            show cat panicked at center
            a "wait...is it kinda hot in here?"
            a "I feel really itchy..."
            show cat allergic1 at center
            a "I think...I was...alergic to fish..."
            scene gameover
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
            $ chosen_boba = renpy.random.choice(["brown_sugar", "taro", "rose_litchi"])
            jump expression chosen_boba

        "Yes":
            a "yayayay -- thank you!!"
            menu:
                "Brown Sugar Boba":
                    jump brown_sugar
                "Taro Boba":
                    jump taro
                "Rose and Litchi Boba":
                    jump rose_litchi
    return

label taiyaki_scene:
    scene taiyaki shop
    show cat happy at center
    a "here we are!!"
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
            scene gameover
            menu:
                "Retry?":
                    jump start
                "Quit like a coward?":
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
    scene gameover
    menu:
        "Retry?":
            jump start
        "Quit":
            return


    return
