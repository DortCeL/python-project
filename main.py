import requests
from dotenv import load_dotenv
import random
import os

load_dotenv()

api_key = os.getenv('NET_NINJA_API_KEY')
url = 'https://api.api-ninjas.com/v1/thesaurus'

target_word = 'power'


print('Preparing word for you')
res = requests.get(
    url, headers={"X-Api-Key": api_key}, params={"word": target_word})
data = res.json()
print('Prep phase complete!')

with open("words.json", "w") as file:
    file.write(str(data))

print('Target word:', target_word)
print('Guess the synonym: ')

# 5 tar moddhe 4 ta antonym thakbe 1 ta synonym thakbe
correct_ans_count = 0
correct_ans_index = random.randrange(1, 5)

for i in range(1, 6):
    if i == correct_ans_index:
        wrd = data["synonyms"][random.randrange(0, len(data["synonyms"]))]
    else:
        wrd = data["antonyms"][random.randrange(0, len(data["antonyms"]))]

    print(str(i) + '. ', wrd, '     ', end='')


print()
print('Your pick: ')
