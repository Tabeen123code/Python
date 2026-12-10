gold_coin = 15
diamond = 4
dragon = 300
total_point = (gold_coin*10)+(diamond*50)
print("YOur score is", total_point)

beat_dragon = total_point > dragon
print("Did I beat the dragon?", beat_dragon)

left_over = gold_coin%3
print("Coins after sharing", left_over)