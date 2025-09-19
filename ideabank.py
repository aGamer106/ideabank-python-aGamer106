import sys


idea = ''
old_ideas = []


script_name = sys.argv[0]
initial = sys.argv[1:]


def old_idea():
    i = 1
    print("Saved ideas:")
    print("---------------------")
    f = open("saved", "r")
    old_ideas = f.read().splitlines()
    for item in old_ideas():
        print(i, ". ", item)
        i += 1
    print("---------------------")


def get_idea():
    while True:
        global idea 
        print("Welcome to Ideabank!")
        idea = input("What is your new idea? ")
        f = open("saved", "r")
        f.write(idea + '\n')
        f.close()
        old_idea()


if(sys.argv[1] == '--add'):
    get_idea()


if(sys.argv[1] == '--list'):
    old_idea()
    exit()


if(sys.argv[1] == '--delete' and len(sys.argv) == 3):
    if(sys.argv[2].isnumeric()):
        print("Deleting idea", end = ' ')
        print(sys.argv[2])
        placeholder = int(sys.argv[2])
        f = open("saved", "r")
        old_ideas = f.readlines()

        with open("saved", "r") as f:
            f.writelines(old_ideas[:placeholder -1] + old_ideas[placeholder :] )
        f.close()
        exit()
    else:
        print("Specify a number after --delete. ")
        exit()


if(sys.argv[1] == '--delete' and len(sys.argv) == 2):
    print("Specify a number after --delete. ")
    exit()
else:
    print("Unknown command! ")
    exit()



