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
            scene sushi
            show cat neutral at center
            a "here we are!!"

        "Boba":
            scene boba
            show cat neutral at center
            a "here we are!!"

        "Taiyaki":
            scene taiyaki
            show cat neutral at center
            a "here we are!!"

        "What's the difference?":
            show cat neutral at center
            a "Sushi is rice and fish wrapped in seaweed (its a savory roll). Boba's a sweet drink with chewy tapioca balls. Taiyaki is a fish-shaped cake (a waffle outside, cake inside) filled with sweet fillings!"
            a "So...what will it be?"
label food_choice_again:
    menu:
        "Sushi":
            scene sushi
            show cat neutral at center
            a "here we are!!"

        "Boba":
            scene boba
            show cat neutral at center
            a "here we are!!"

        "Taiyaki":
            scene taiyaki
            show cat neutral at center
            a "here we are!!"
    