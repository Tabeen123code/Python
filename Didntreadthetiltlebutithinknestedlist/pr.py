matrix = [
    [1, 2, 3], 
    [4, 4, 6], 
    [7, 8, 9]
]

print(matrix[0][1])




data = {
    "user" : [
        {
            "id" : 1, 
            "name" : "Tabeen", 
            "posts" : [101, 102]
        }, 
        {
            "id" : 2, 
            "name" : "Tahmid", 
            "posts" : []
        }
    ]
}

print(data["user"][0]["name"])




for user in data["user"]:
    print(
        user["name"], 
        "has", 
        len(user["posts"]), 
        "post(s)"
    )