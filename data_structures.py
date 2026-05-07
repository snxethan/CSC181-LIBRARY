
def dictionary_example():

    ## A dictionary stores data as key-value pairs.
    ## It is good for looking things up by name/key really fast.
   
    ## use a dictionary when each item has a unique label
    ## like an ID, username or produc name

    # item to dollars spent
    weekend_meals = {
        "Saturday breakfast burrito": 9.50,
        "Saturday ramen": 13.25,
        "Sunday coffee": 5.00,
    }

    weekend_meals["Sunday taco plate"] = 11.75
    total_spent = sum(weekend_meals.values())

    print(weekend_meals)
    print(total_spent)


def list_example():
        ## A list is an ordered changeable collection.
        ## It allows duplicates and keeps insertion order.
       
        ## i can use a list when sequence matters,
        ## such as a schedule, queue, or top-10 ranking.

    ## plan for the week in order
    gym_plan = ["Leg day", "Push day", "Rest", "Pull day"]
    gym_plan.append("Cardio")
    gym_plan.insert(2, "Core")

    print(gym_plan)
    print(gym_plan[0])
    print(len(gym_plan))


def set_example():
    ## A set is an unordered collection of unique items.
    ## It removes duplicates automatically.

    ## use a set when only want unique values and for quick membership checks.
## duplicates
    song_requests = [
        "Blinding Lights",
        "Levitating",
        "Blinding Lights",
        "As It Was",
        "Levitating",
    ]
    unique_requests = set(song_requests)

    print(song_requests)
    print(unique_requests)
    print(len(unique_requests))


def tuple_example():
    ## A tuple is ordered like a list but it cant be changed after its made.

    ## use a tuple for fixed data like coordinates or constant records.

    ## Fixed locations
    clue_point = (42.3409, -71.0896)  # (latitude, longitude)
    start_point = (42.3398, -71.0901)

    print(start_point)
    print(clue_point)
    print(clue_point[0])




dictionary_example()
list_example()
set_example()
tuple_example()