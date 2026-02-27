
print("Welcome to you're personal journey and diarry app")

'''
The Options the User have is To write a new entery
to see all exisiting enteries
To filter based on date or keyword the date will be 

'''
import datetime as dt
now =dt.datetime.ctime(dt.datetime.today())


f =open('myJournal.txt','a+')
d = open('myJournal.txt','r+')
inp = '' 
key= ''
journals=dict()
lineofJ = []

for x in d:
   print(x,"...")
   if ("Written on" in x):
     if(not key and not lineofJ):
        key=x
        print("The first key is "+x)
     else:
        print("The Current key is",key)
        print("the list of current journal is",lineofJ)
        journals[key]=lineofJ
        key=x
        lineofJ.clear()
        
   else:
      lineofJ.append(x)
d.close()

while(inp!='4'):
    print("...............................")
    print("Please enter 1 to Write a New Entery")
    print("Please enter 2 to see all existing Entery")
    print("Please enter 3 to filter based on a keyword or date example: Feb 27")
    print("Enter 4 to exit the app")
    inp=input()
    if(inp=='1'):
        print("You can write now write endl when you finish writing")
        lines = []
        while True:
         myText= input()
         if(myText=="endl"):
            break
         lines.append(myText)
        f.write("\nWritten on "+now)
        for x in lines:
           f.write("\n"+x)
           journals["Written on "+now]=lines
        print("Saved Succsessfully")
    elif(inp=='2'):
        keys = list(journals.keys())
        for x in keys:
           print("\n"+x)
           for z in journals[x]:
              print(z)
    elif(inp=='3'):
        print("Enter the date or key word")
        keyword=input()
        keys = list(journals.keys())
        for x in keys:
          if(keyword in x):
            print(x)
            print(journals[x])
            break
          else:
             list1=journals[x]
             for y in list1:
              if (keyword in y):
                  print(x)
                  print(journals[x])
                  break
        else:
           print("there is no such keyword")
             
            
    elif(inp=='4'):
        break
    else:
        print("please enter a correct value ")

f.close()