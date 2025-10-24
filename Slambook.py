import sys

def initial_slambook():
    rows, cols = int(input("Please enter number of yours : ")), 5
    slam_book = []
    print(slam_book)
    
    for i in range(rows):
        print("\nEnter contact %d details in the following order (ONLY) : " % (i+1))
        print("NOTE : * indicates mandatory fields")
        print("********************************************************************************************************************************************************")
        
        temp = []
        for j in range(cols):
            if j == 0:
                temp.append(str(input("Enter name* : ")))
                if temp[j] == '' or temp[j] == ' ':
                    sys.exit("Name is a mandatory field. Process exiting due to blank field...")
            
            elif j == 1:
                temp.append(int(input("Enter number* : ")))
            
            elif j == 2:
                temp.append(str(input("Enter something about your friend : ")))
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None  
            
            elif j == 3:
                temp.append(str(input("Enter D.O.B (dd/mm/yyyy) : ")))
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None  
            
            elif j == 4:
                temp.append(int(input("Enter the year you became friends : ")))
        
        slam_book.append(temp)
    
    print(slam_book)
    return slam_book

def menu():
    print("********************************************************************************************************************************************************")
