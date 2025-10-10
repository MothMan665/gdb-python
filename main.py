import os

dbFile = ""


def dbfind():
    global dbFile  # declears dbFile as global var
    for dbFile in os.listdir("."):  # lists files directory
        if dbFile.endswith(".gdb"):  # finds file with gdb extention
            break
    else:
        mkfile()  # if .gdb cant be found runs mkfile funk


def mkfile():
    open("data.gdb", "a").close()  # creats a file caled data.gdb
    print("file made")
    dbfind()


def dbRead(db):
    db = open(db, "r")  # opens file in read mode


def dbWrite(db):
    db = open(db, "w")  # opens file in write mode
    usr = str(input(""))
    match usr:
        case "m" | "mkentry" | "mk":
            print()


def help(funk):
    print()


def inputs():
    usr = str(input(": ")).lower()
    match usr:
        case "w" | "write":
            print("opened in write mode")
            dbWrite(dbFile)
        case "r" | "read":
            print("opened in read mode")
            dbRead(dbFile)
        case "h" | "help":
            help(inputs)


dbfind()
dbRead(dbFile)
# db = Path("")
# db = open()
