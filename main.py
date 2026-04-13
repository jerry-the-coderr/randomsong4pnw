import requests
from bs4 import BeautifulSoup
import random

# gets the site's html in plain txt
def call_site(url):
    response = requests.get(url)
    html = response.text
    soup = BeautifulSoup(html , 'html.parser')
    # selects the specific 'song' classes
    Songs = soup.select('.letter-section ul li a')
    
    
    return soup , Songs
# makes it readable and usable

def shitFilter(sample):
    while ('\t' in sample) or ('\r' in sample ) or ('\n' in sample ):
        sample = sample.replace('\t' , '')
        sample = sample.replace('\r' , '')
        sample = sample.replace('\n' , '')
    return sample

def listoutsongs(Songs , Songs_Sorted):
    
    # need to filter the song variable 
    for Song in Songs:
        song_name = shitFilter(Song.text)
        link = Song.get("href")
        Songs_Sorted[song_name] = link


url = 'https://pnwchords.com/chords/'
soup , Songs = call_site(url)
Songs_Sorted = {}

listoutsongs(Songs, Songs_Sorted)
# print(Songs_Sorted)

def getRandomSong():
    name , link = list(Songs_Sorted.keys()), list(Songs_Sorted.values())
    index = random.randint(0, len(name))
    song, song_link = name[index] , link[index]
    return song , song_link
RandomSong , songLink = getRandomSong()
import webbrowser
webbrowser.open(songLink)
