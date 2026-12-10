import greeting_module

greeting_module.greet("Raif")
greeting_module.greet("Saf")
greeting_module.goodbye("Baif")

name = input("Enter your name: ")
greeting_module.greet(name)

from greeting_module import greet
greet("Suiiui")