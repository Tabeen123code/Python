class Guest:
    def __init__(self, name):
        self.name = name

    def welcome(self):
        print("Welcome", self.name)

    def room_service(self):
        print("Regular room service is available.")

class Regular(Guest):
    pass

class VIP(Guest):
    def welcome(self):
        super().welcome()
        print("You have seen a complimentary upgrade.")

    def roomservice(self):
        print("VIP room service is available.")

guest1 = Regular("Sara")
guest2 = VIP("Amar")

guest1.room_service()
guest1.welcome()

guest2.room_service()
guest2.welcome()