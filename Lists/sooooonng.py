playlist = [
    "Life Goes On", 
    "Pet Peeves", 
    "Muga Million", 
    "Worlds Smallest Violin", 
    "Demon Time"
]

print("Number of songs: ", len(playlist))
print("First Song: ", playlist[0])
print("Last song: ", playlist(-1))

print("Top three songs: ", playlist[:3])
print("Last two: ", playlist[-2:])

playlist[2] = "Faded"

playlist.append("Believer")
playlist.insert(0, "Du Bist Gut Genug")

playlist.remove("Believer")
removed_song = playlist.pop()
print("Removed: ", removed_song)

playlist.sort()

song = input("\nEnter a song to add: ")
playlist.append(song)
playlist.sort()
print("Total songs: ", len(playlist))

search = input("Enter a song: ")
if search in playlist:
    print("Song Found")
else:
    print("Song not found")

print("\n ===FINAL ANALYSIS===")
for index, song_item in enumerate(playlist, start=1):
    print(index, "-", song_item)