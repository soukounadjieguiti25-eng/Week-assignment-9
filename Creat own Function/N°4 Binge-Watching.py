# Question 4 : Binge-Watching Time Converter

def convert_minutes(numberofepisodes, durationperepisode):
    total_minutes = numberofepisodes * durationperepisode

    hours = total_minutes // 60
    remaining_minutes = total_minutes % 60

    return hours, remaining_minutes


print(convert_minutes(5, 45))