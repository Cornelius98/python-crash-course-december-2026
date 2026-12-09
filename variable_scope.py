#Local scope - variable defined and only used inside local scope
def sayName():
    local_variable = 20
    print("Local variable: ", local_variable)


sayName()
#print(local_variable) #error undefined

#Global scope - variable defines global scope, used inside local and global scopes
global_variable = 100


def testFuntion():
    #Print global variable in local scope
    print("Global variable in local scope: ", global_variable)


testFuntion()

#Print global variable in global scope
print("Global Variable in Global Scope: ", global_variable)
