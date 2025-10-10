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
    db = open(db, "a")  # opens file in write mode
    usr = str(input(""))
    match usr:
        case "m" | "mkentry" | "mk":  # makes a entry into databace table
            print()
        case "d" | "deleat" | "rm" | "rmentry":  # removes entry form db table
            print()
        case "mt" | "mktable" | "mkt":  # makes a new table
            print()
        case "rmt" | "rmtable":
            print()
        case "i" | "init":
            print("initalising database")
            db.write("ENTRYS::0x0, ")
        case ValueError:
            print("invalid syntax try agin")
            dbWrite()


def help(funk):
    match funk:
        case "inputs":
            print("")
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
