import sys

class year2027:
    def __init__(self, luck, love, you, bug_count):
        self.luck = luck
        self.love = love
        self.bug_count = bug_count
        if you == "myType":
            self.love += 520
            self.luck = sys.maxsize
            self.bug_count = 0
            print("my love:", self.love, "your luck:", self.luck, "new year bug:", self.bug_count, "!")

lover = year2027(0, 0, "myType", 100)
