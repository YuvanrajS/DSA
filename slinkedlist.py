class Node:
    def __init__(self,data):
        self.data = data
        self.addr = None
        
class Single_Linked_List:
    def __init__(self):
        self.head = None
    
    def insert_at_last(self,val):
        newNode = Node(val)
        if self.head is None:
            self.head = newNode
        else:
            temp = self.head
            while temp.addr != None:
                temp = temp.addr
            temp.addr = newNode
            
    def display(self):
        if self.head is None:
            print("No Nodes in Linked List")
        else:
            temp = self.head
            while temp:
                print(temp.data,end = "->")
                temp = temp.addr
                
    def length(self):
        if self.head is None:
            print("No nodes to count")
        else:
            temp = self.head
            cnt = 0
            while temp:
                cnt += 1
                temp = temp.addr
            return cnt 
        
    def insert_at_first(self,val):
        newNode = Node(val)
        if self.head is None:
            self.head = newNode
        else:
            newNode.addr = self.head
            self.head = newNode
            
    def insert_at_loc(self,val,loc):
        newNode = Node(val)
        if loc <= 0:
            print("Enter location above 0")
        elif loc == 1:
            newNode.addr = self.head
            self.head = newNode
        elif loc == self.length() + 1:
            temp = self.head
            while temp.addr != None:
                temp = temp.addr
            temp.addr = newNode
        elif loc > self.length():
            print("Enter location less than ->",self.length())
        else:
            temp = self.head
            cnt = 1
            while temp.addr != None and cnt < loc -1:
                temp = temp.addr
                cnt += 1
            newNode.addr = temp.addr
            temp.addr = newNode          
        
    def delete_at_last(self):
        if self.head is None:
            print("No nodes to remove")
        else:
            temp = self.head
            while temp.addr.addr != None:
                temp = temp.addr
            temp.addr = None
    
    def delete_at_fist(self):
        if self.head is None:
            print("No nodes")
        else:
            self.head = self.head.addr
            
    def delete_at_loc(self,loc):
        if self.head is None:
            print("No nodes to remove")
        elif loc <= 0:
            print("Enter location above 0")
        elif loc == 1:
            self.delete_at_first()
        elif loc == self.length():
            self.delete_at_last()
        elif loc > self.length():
            print("Enter loction less than ->",self.length())
        else:
            temp = self.head
            cnt = 1
            while temp.addr != None and cnt < loc -1:
                temp = temp.addr
                cnt += 1
            temp.addr = temp.addr.addr
            

s1 = Single_Linked_List()
while True:
    
    print("------Single Linked List Operations------")
    print("1.Insert at Last \n2.Insert at First \n3.Insert at Location \n4.Display \n5.Length \n6.Delete at Last \n7.Delete at First \n8.Delete at Location")
    opt = int(input("Enter the option: "))
    match opt:
        case 1:
            val = input("Enter the value:")
            s1.insert_at_last(val)
        case 2:
            val = input("Enter the value:")
            s1.insert_at_first(val)
        case 3:
            val = input("Enter the value:")
            loc = int(input("Enter the location: "))
            s1.insert_at_loc(val, loc)
        case 4:
            s1.display()
        case 5:
            print("Total length of SLL ->",s1.length())
        case 6:
            s1.delete_at_last()
        case 7:
            s1.delete_at_first()
        case 8:
            loc = int(input("Enter the location to remove: "))
            s1.delete_at_loc(loc)
        case _:
            print("Invalid option")
            exit()
