import turtle, pandas
image = "IMG_9340.gif"

screen = turtle.Screen()
screen.title("Germany States Game")
screen.addshape(image)
turtle.shape(image)

# def get_mouse_coor(x,y):
#     print(x,y)
#
# turtle.onscreenclick(get_mouse_coor)

data = pandas.read_csv("16_states.csv")
all_states = data.state.to_list()
score = 0
guess_state =[]

while len(guess_state) < 16 :
    answer_state = screen.textinput(title=f'{score}/16 States Correct ', prompt="What's another state's name ?").title()
    if answer_state == "Exit":
        missing_states = []
        for state  in all_states :
            if state not in guess_state :
                missing_states.append(state)
        df = pandas.DataFrame(missing_states)

        df.to_csv("Missing_States")

        break

    for row in all_states:
        if answer_state == row :
            guess_state.append(answer_state)
            score +=1
            t = turtle.Turtle()
            t.hideturtle()
            t.penup()
            state_date = data[data.state == answer_state]
            t.goto(state_date.x.item(), state_date.y.item())
            t.write(answer_state, align="center", font=("Courier", 16, "bold"))


