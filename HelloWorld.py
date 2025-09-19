#//lol, went to use wrong comment syntax, excited for this class!
#the program is a simple while loop that iterates till the string disappears, it's hello+goodbye

def main():

    print("Hello World")
    goodbyeString="Goodbye World!"

    while goodbyeString !="":
        print(f"{goodbyeString}")
        goodbyeString=goodbyeString[:-1]
        

if __name__ == "__main__": #the little tutorial was out of date, just needed the snippet for formating
    main()

