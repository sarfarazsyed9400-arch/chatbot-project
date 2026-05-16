from datetime import datetime
def greet_user(name):
    hour=datetime.now().hour

    if 5<=hour<12:
        period="Morning"
    elif 12<=hour<20:
        period="Afternoon"
    else:
        period="Night" 

    greeting=f"Good {period}, {name}!"
    return greeting

if __name__=="__main__":
    name=input("Enter your name: ").strip()
    if not name:
        name="sir"

    print(greet_user(name))
    print(f"Current time: {datetime.now().strftime('%I:%M %p')}")    
           