#Method Overloading Example
'''
class Followers:

    def __init__(self,count):
        self.count = count

    def __add__(self,other):
        return Followers(self.count + other.count)

    def __str__(self):
        return str(self.count)

follower_1 = Followers(1000)
follower_2 = Followers(2000)

followers = follower_1 + follower_2

print(follower_1)
print(follower_2)
print(followers)
'''
#Abstraction
'''
    Hiding the implementation details and showing only whatever is necessary.

    In Python, it is implemented using "abc" module.

    We use ABC class, then abstract method
'''
from abc import ABC, abstractmethod

class Content(ABC):

    @abstractmethod
    def upload(self):
        pass

    @staticmethod
    def upload_content(name):
        if name == "Photo":
            content = Photo()
            content.upload()

        elif name == "Video":
            content = Video()
            content.upload()

        elif name == "Reel":
            content = Reel()
            content.upload()

        else:
            print("Invalid Input")        

class Photo(Content):

    def upload(self):
        print("Uploading Photo")
        print("Uploaded")

class Video(Content):

    def upload(self):
        print("Uploading Video")
        print("Uploaded")

class Reel(Content):

    def upload(self):
        print("Uploading Reel")
        print("Uploaded")

Content.upload_content("Reel")

















