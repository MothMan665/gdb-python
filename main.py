import os

dbFile = ""  # global var for db file name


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
    print("init the DB by going to write mode and using i")
    dbfind()


def dbRead(db):
    db = open(db, "r")  # opens file in read mode
    print(db.read())


def dbWrite():
    #    db = open(db, "a")  # opens file in write mode
    try:
        usr = str(input("enter write option: ")).lower()
    except ValueError:
        print("invalid syntax try agin")
        dbWrite(dbFile)
    except SyntaxError:
        print("invalid syntax try agin")
        dbWrite(dbFile)
    match usr:
        case "m" | "mkentry" | "mk":  # makes a entry into databace table
            mkentry(dbFile)
#            db.Write()
        case "d" | "delete" | "rm" | "rmentry":  # removes entry form db table
            print()
        case "i" | "init":
            init(dbFile)
        case "h" | "help":
            help("dbwrite")
        case "e" | "exit":
            inputs()


def mkentry(db):
    db = open(db, "r")
    content = db.readlines()
    dbSize = content[0]
    dbData = content[1]
    entrys = dbSize.find("ENTRYS::") + 8
    rowint = dbSize.find("ROWS::") + 6
    
    entryID = entrys + 1
    print(dbData)


    row = f", {data}"
    rowEntry = rowEntry + row
    entry = f"{entrysID}{rowEntry}"

    print(rowint)
    print(entryID)
    print(dbSize)
#    print(*dbmeta, sep="\n")
#    db = open(db, "a")


def init(db):
    datatypes = ["str", "int", "float", "bool"]
    db = open(db, "w")  # opens in write mode
    print("initalising database")
    rowint = int(input("number of rows: "))  # gets row number
    rowint = rowint + 1
    db.write(f"ENTRYS::0, ROWS::{rowint}\n")  # writes db file meta data
    rowint = rowint - 1
    hex(rowint)
    dbrows = "ID,"
    while True:
        print(rowint)
        rowname, rowtype = str(input("enter row name and type: ")).split()  # stiches rows ito one var
        try:
            rowtype in datatypes
        except ValueError:
            print("invalid Data Type")
            continue
        else:
            print("data type invalid")
            continue
        rowname = rowname.upper()
        rowtype = rowtype.upper()
        row = f" {rowname}::{rowtype},"
        dbrows = dbrows + row
        rowint = rowint - 1
        if rowint == 0:
            db.write(dbrows)
            db.write("\n \n")
            dbWrite(dbFile)


def help(funk):
    match funk:
        case "inputs":
            print("")
            inputs()
        case "dbwrite":
            print("")
            dbWrite(dbFile)
        case ValueError:
            print("invalid funk swithching to mode selection")
            inputs()


def inputs():
    print("Read Mode        r")
    print("Write Mode       w")
    print("Help             h")
    print("Exit             e")
    usr = str(input("select mode: ")).lower()
    match usr:
        case "w" | "write":
            print("opened in write mode")
            dbWrite()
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
