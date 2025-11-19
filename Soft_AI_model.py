def im_bored():
    x = input("Hi how's it going?")
    while True: 
        y = input("What do you think about that?")
        if y.lower() in ['exit', 'quit', 'bye']:
            print("Goodbye!")
            break
im_bored()