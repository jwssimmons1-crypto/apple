import turtle as trtl
import random as rand


#-----setup-----
apple_image = "apple.gif"
wn = trtl.Screen()
wn.bgpic("background.gif")
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image)
wn.tracer(0)


letter_database = ['a','b','c','d','e','f','g','h','i','j','k','l','m',
                   'n','o','p','q','r','s','t','u','v','w','x','y','z']


# Five x-positions for the apples across the tree
APPLE_X_POSITIONS = [-200, -100, 0, 100, 200]
APPLE_Y = 140  # Height apples sit at


# Create five apple turtles
apples = []
for i in range(5):
    a = trtl.Turtle()
    a.penup()
    a.hideturtle()
    apples.append(a)


apple_letters = ["", "", "", "", ""]

#-----score tracker setup-----
score_turtle = trtl.Turtle()
score_turtle.hideturtle()
score_turtle.penup()
score_turtle.color("black")
score_turtle.goto(400, 250) 


letters_typed = 0  


#-----functions-----

def update_score():
    score_turtle.clear()
    score_turtle.write(
        "Score: " + str(letters_typed) + " / 26",
        font=("Arial", 24)
    )
    wn.update()

def draw_single_apple(index):
    if len(letter_database) == 0:
        return

    rand_index = rand.randint(0, len(letter_database) - 1)
    letter = letter_database.pop(rand_index)
    apple_letters[index] = letter


    a = apples[index]
    a.clear()


    x = APPLE_X_POSITIONS[index]


    a.shape(apple_image)
    a.goto(x, APPLE_Y)
    a.showturtle()

    a.goto(x, APPLE_Y - 40)
    a.color("white")
    a.write(letter, align="center", font=("Arial", 36, "bold"))

    a.goto(x, APPLE_Y)
    wn.update()


# --setup_all_apples--

def setup_all_apples():
    for i in range(5):
        draw_single_apple(i)
    update_score()

# --drop_apple--

def drop_apple(index):
    global letters_typed
    letters_typed += 1


    a = apples[index]
    a.clear()
    apple_letters[index] = ""


    x = APPLE_X_POSITIONS[index]


    a.goto(x, APPLE_Y)
    a.showturtle()
    for _ in range(35):
        a.sety(a.ycor() - 11)
        wn.update()


    a.hideturtle()
    a.clear()

    if len(letter_database) > 0:
        draw_single_apple(index)
    else:
        apple_letters[index] = ""


    update_score()
    check_win()

def check_key(letter):
    def callback():
        for i in range(5):
            if apple_letters[i] == letter:
                drop_apple(i)
                return
    return callback

def check_win():
    if letters_typed == 26:
        for a in apples:
            a.clear()
            a.hideturtle()
        win_turtle = trtl.Turtle()
        win_turtle.hideturtle()
        win_turtle.penup()
        win_turtle.color("white")
        win_turtle.goto(0, 0)
        win_turtle.write("You Win!", align="center", font=("Arial", 60, "bold"))
        wn.update()

setup_all_apples()

for letter in 'abcdefghijklmnopqrstuvwxyz':
    wn.onkeypress(check_key(letter), letter)


wn.listen()
wn.mainloop()



