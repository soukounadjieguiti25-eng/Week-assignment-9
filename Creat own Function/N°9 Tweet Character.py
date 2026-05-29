# Question 9 : Tweet Character Limit Feature
def validate_tweet(input_text):
    if len(input_text) <= 140:
        return input_text
    else:
        return input_text[:140] + "..."


text = "Python is amazing! " * 20
print(validate_tweet(text))