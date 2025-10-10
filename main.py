import os

dbFile = ""  # global var for  db file name


def dbfind():
    global dbFile  # declears dbFile as global var
    for dbFile in os.listdir("."):  # lists files directory
        if dbFile.endswith(".gdb"):  # finds file with gdb extention
            break
    else:
        usr = str(input("no db file found do you want to make one [Y/n] ")).lower()  # asks weather usr wants db file to be made
        match usr:
            case "y":
                mkfile()  # if .gdb cant be found runs mkfile funk
            case "n":
                exit()
            case ValueError:
                print("invalid syntax try again")
                dbfind()


def mkfile():
    open("data.gdb", "a").close()  # creats a file caled data.gdb
    print("db file made")
    dbfind()  


def dbRead(db):
    db = open(db, "r")  # opens file in read mode


def dbWrite(db):
    db = open(db, "w")  # opens file in write mode
    usr = str(input(""))
    match usr:
        case "m" | "mkentry" | "mk":
            print()
        case "d" | "deleat":
            print()
        case ValueError:
            print("invalid syntax try agin")
            dbWrite()


def help(funk):
    match funk:
        case "inputs":

            inputs()


def inputs():
    usr = str(input("select mode: ")).lower()
    match usr:
        case "w" | "write":
            print("opened in write mode")
            dbWrite(dbFile)
        case "r" | "read":
            print("opened in read mode")
            dbRead(dbFile)
        case "e" | "exit":
            exit()
        case "h" | "help":
            help("inputs")
        case ValueError:
            print("invalid syntax try again")
            inputs()


dbfind()
inputs()
# db = Path("")
# db = open()
