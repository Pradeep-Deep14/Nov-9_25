class MyList:
    def __init__(self,lst):
        self.lst = lst
    
    def my_func(self):
        b=self.lst[0][2]+sum(self.lst[1][:])
        return b
    
my_list=MyList([[1,2,5],[6,8,10]])

print(my_list.my_func())

# Output: 29
# Explanation: 5 + 6 + 8 + 10 = 29
# The function my_func calculates the sum of the third element of the first list (5) 
# and all elements of the second list (6 + 8 + 10).