#Utilize the 'import' function to import the random and matplotlib libraries
import random       
import matplotlib.pyplot as plt     

#Class that can simulate a die of any number of sides. Here I've chosen 20.
class Die:                          
   
    def __init__(self, Sides=20):
        self.Sides = Sides

    def RollDie(self):
        RolledNum.append(random.randint(0, self.Sides))

        """Generates a random number 
        
        and stores that number to the RolledNum list"""


#Object that creates the 20 sided die
CastDie = Die(20)       


#Lists that store the results of the Roll count and Rolled Number's respectively
Rolls = []
RolledNum = []


#For loop that simulates the rolls
for i in range(1001):
    Rolls.append(i)
    CastDie.RollDie()



#The configuration for the chart layout
plt.xlabel('Roll Count')
plt.ylabel('Numbers Rolled')
plt.scatter(Rolls, RolledNum, edgecolors='none',s=10)
plt.show()

