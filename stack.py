class Library:
    def __init__ (self, maxSize:int):
        self.stack = []
        self.maxSize = maxSize

    def IsFull (self):
        if len(self.stack) == self.maxSize:
            return True 
        else:
            return False
        
    def IsEmpty(self):
        if len(self.stack) == 0:
            return True 
        else:
            return False
    def display (self):
        if self.IsEmpty():
            print("Stack has no Elements")
        else:
            for i in range(len(self.stack)-1,-1,-1):
                print(self.stack[i])
                
    def push(self,book):
        if self.IsFull():
            self.stack.append([])
        self.len(stack[-1]).append(book)
        print(f"{book} is added")
        
    def pop(self):
        if self.IsEmpty():
            print("No Book in the stack")
        else:
            self.stack.pop()
        
    def pop_at(self,index):
        if 0 < index or index >= len(self.stack):
            print("Invalid Index")
        else:
            remove_book = self.stack[index].pop()
            print (f"{book} removed")
            
lib = Library(3)

lib.push("Maths")
lib.push("Physics")
lib.push("Chemistry")
lib.push("Biology")
lib.push("English")

lib.display()

lib.pop()
lib.pop_at(0)

lib.display()
