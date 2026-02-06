# Default values
calories = 0
daily_goal = 2900
# Usually food
dt_food = {
    'egg':150,
    'rice':250,
    'shake':900,
    'pasta':300
}

while calories < daily_goal:
    food = (input(f"\nEnter the food name or type (exit): ")).lower()
    if food == "exit":
        break
    if food in dt_food:
        amount = dt_food[food]
        calories += amount
        print(f"added {food} ({amount}Kcal.) Total: {calories} Kcal")
    else:
        try:
            new_calories = int(input(f"calories not found for {food}, please enter the calories:"))
            dt_food[food]= new_calories
            calories += new_calories

        except ValueError:
             print('\nEnter a valid input')
             remaining = daily_goal - calories
    remaining = daily_goal - calories
    if remaining > 0:
        print(f'You need {remaining} more calories to hit your goal')


print(f"\nTarget achieved! total {calories} kcal.")
              