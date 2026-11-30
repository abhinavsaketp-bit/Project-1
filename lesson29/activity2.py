from abc import ABC, abstractmethod

class Animal(ABC):

    def move(self):
            pass

class Human(Animal):
      def move(self):
            print("I can walk")
class Lion(Animal):
      def move(self):
        print("I can walk as well")
class Snake(Animal):
     def move(self):
          print("I can crawl")

H=Human()
H.move()

L=Lion()
L.move()

S=Snake()
S.move()

