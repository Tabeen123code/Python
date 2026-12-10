pl1 = 1000
pl2 = 809
pl3 = 1508

average = (pl1 + pl2 + pl3) / 3

print(f"Pl1 vs Pl2 : {pl1 > pl2}")
print(f"Pl2 vs Average : {pl2 >= average}")
print(f"Pl3 is highest, {pl3 > pl1 and pl3 > pl2}")

highest = max(pl1, pl2, pl3)
print(f"\nHighest score : {highest}")