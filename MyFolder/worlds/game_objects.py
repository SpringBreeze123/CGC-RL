from enum import Enum
import random

"""
The following classes are the types of objects that we are currently supporting 
"""

class Entity:
    def __init__(self,i,j,k=0): #row and column
        self.i = i
        self.j = j
        self.k = k        

    def change_position(self,i,j,k=0):
        self.i = i
        self.j = j
        self.k = k
        
    def idem_position(self,i,j,k=0):
        return self.i==i and self.j==j and self.k==k

    def interact(self, agent, action):
        return True

    def leaving(self):
        pass

class Agent(Entity):
    def __init__(self,actions,i,j,k=0):
        super().__init__(i,j,k=0)
        self.actions = actions
        self.has_box = False
        self.has_key1 = False
        self.has_key2 = False
        self.door1_unlock = False
        self.door2_unlock = False

    def get_actions(self):
        return self.actions

    def is_carrying_box(self):
        return self.has_box

    def is_carrying_key1(self):
        return self.has_key1
    
    def is_carrying_key2(self):
        return self.has_key2
    
    def is_door1_unlock(self):
        return self.door1_unlock
    
    def is_door2_unlock(self):
        return self.door2_unlock

    def __str__(self):
        return "A"

class Obstacle(Entity):
    def __init__(self,i,j,k=0,label="X"):
        super().__init__(i,j,k=0)
        self.label = label

    def interact(self, agent, action):
        return False

    def __str__(self):
        return self.label

class Key(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True

    def interact(self, agent, action):
        if self.in_map and not agent.has_key:
            agent.has_key = True
            self.in_map = False        
        return True

    def __str__(self):
        if self.in_map:
            return "k"
        return " "

class Buttom(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True
        self.is_pressed = False

    def interact(self, agent, action):
        if not self.in_map:
            return True
        if not self.is_pressed and action == Actions.jump:
            self.door.in_map = False
            self.is_pressed = True
        return True

    def add_door(self, door):
        self.door = door

    def __str__(self):
        if not self.in_map:
            return " "
        if self.is_pressed:
            return "p" # button is pressed
        return "u" # buttom up

class CookieButtom(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)

    def interact(self, agent, action):
        # removing all the cookies
        for c in self.cookies:
            c.in_map = False
        # removing all the keys
        for k in self.keys:
            k.in_map = False

        # adding one cookie at random
        # Cookie in the room sequence: [b,b,g,g,r,r]
        c = random.choices(self.cookies, weights=(5,5,5,5,40,40),k=1) # This function will return a list so convert the list into single obj (done in next line)
        c = c[0]
        c.in_map = True

        # adding one key at random
        # Cookie in the room sequence: [b,b,g,g,r,r]
        k = random.choices(self.keys, weights=(5,5,35,35,10,10), k=1) # This function will return a list so convert the list into single obj (done in next line)
        k = k[0]
        k.in_map = True
        # print(f"Interacting: Cookie: {c.i,c.j}; key: {k.i,k.j}")
        return True, agent

    def add_cookies(self, cookies):
        self.cookies = cookies
    
    def add_keys(self, keys):
        self.keys = keys

    def __str__(self):
        return "b"
    
class CKey(Entity):
    def __init__(self, i, j, k=0):
        super().__init__(i, j, k=0)
        self.in_map = True
    
    def leaving(self):
        if self.in_map:
            self.in_map = False
    
    def __str__(self):
        if self.in_map:
            return "k"
        return " "


class Door(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True

    def interact(self, agent, action):
        if self.in_map and agent.has_key:
            agent.has_key = False
            self.in_map = False
        return not self.in_map

    def __str__(self):
        if self.in_map:
            return "z"
        return " "
    
class Cookie(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True

    def leaving(self):
        if self.in_map:
            self.in_map = False

    def __str__(self):
        if self.in_map:
            return "c"
        return " "



class Empty(Entity):
    def __init__(self,i,j,k=0,label=" "):
        super().__init__(i,j,k=0)
        self.label = label

    def __str__(self):
        return self.label
    
############# Second case study objects #######################

class KeyButton(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)

    def interact(self, agent, action):
        # removing all the cookies
        for c in self.cookies:
            c.in_map = False
        # removing all the first keys
        for k1 in self.keys1:
            k1.in_map = False
        # removing all the Second keys
        for k2 in self.keys2:
            k2.in_map = False
        # removing all the first Doors
        for d1 in self.doors1:
            d1.in_map = False
        # removing all the Second Doors
        for d2 in self.doors2:
            d2.in_map = False
        # Get rid of the  key agent has
        agent.has_key1 = False
        agent.has_key2 = False
        agent.door1_unlock = False
        agent.door2_unlock = False

        

        # adding one cookie at random
        prob_cookie_greenRoom = 10
        prob_cookie_redRoom = 80
        prob_cookie_blueRoom = 10
        prob_key1_greenRoom = 80
        prob_key1_redRoom = 10
        prob_key1_blueRoom = 10
        prob_key2_greenRoom = 10
        prob_key2_redRoom = 10
        prob_key2_blueRoom = 80
        # NOTE: Check ALL Sequence for key domain: 
        # Cookie in the room sequence: [b,g,r]
        cookie_indexes = [i for i in range(3)]
        c_index = random.choices(cookie_indexes, weights=(prob_cookie_blueRoom,prob_cookie_greenRoom,prob_cookie_redRoom),k=1) # This function will return a list so convert the list into single obj (done in next line)
        c_index = c_index[0]
        self.cookies[c_index].in_map = True
        
        # Door sequence: [b,g,r]
        # Doors are present based on the cookie index
        self.doors1[c_index].in_map = True
        self.doors2[c_index].in_map = True

        # Generate the keys in the random rooms
        # Key1 and Key2 sequence: [b,b,g,g,r,r]
        # for the first key
        keys1_indexes = [i for i in range(6)]
        k1_index = random.choices(keys1_indexes, weights=(prob_key1_blueRoom/2,prob_key1_blueRoom/2,prob_key1_greenRoom/2,prob_key1_greenRoom/2,prob_key1_redRoom/2,prob_key1_redRoom/2),k=1)
        k1_index = k1_index[0]
        self.keys1[k1_index].in_map = True
        # for the second key
        keys2_indexes = [i for i in range(6)]
        k2_index = random.choices(keys2_indexes, weights=(prob_key2_blueRoom/2,prob_key2_blueRoom/2,prob_key2_greenRoom/2,prob_key2_greenRoom/2,prob_key2_redRoom/2,prob_key2_redRoom/2),k=1)
        k2_index = k2_index[0]
        self.keys2[k2_index].in_map = True

        # Change the location of k1 and k2 wrt to cookie, if they are in the same room change the 
        cookie_key1_concide = False
        cookie_key2_concide = False
        # Check for k1
        if (c_index*2)+1==k1_index or c_index*2==k1_index:
            cookie_key1_concide = True
        while cookie_key1_concide:
            # Make all the keys disapear
            for k1 in self.keys1:
                k1.in_map = False
            # Choose randomly again
            k1_index = random.choices(keys1_indexes, weights=(prob_key1_blueRoom/2,prob_key1_blueRoom/2,prob_key1_greenRoom/2,prob_key1_greenRoom/2,prob_key1_redRoom/2,prob_key1_redRoom/2),k=1)
            k1_index = k1_index[0]
            self.keys1[k1_index].in_map = True
            if (c_index*2)+1==k1_index or c_index*2==k1_index:
                cookie_key1_concide = True
            else:
                cookie_key1_concide = False

        # Check for k2
        if (c_index*2)+1==k2_index or c_index*2==k2_index:
            cookie_key2_concide = True
        while cookie_key2_concide:
            # Make all the keys disapear
            for k2 in self.keys2:
                k2.in_map = False
            # Choose randomly again
            k2_index = random.choices(keys2_indexes, weights=(prob_key2_blueRoom/2,prob_key2_blueRoom/2,prob_key2_greenRoom/2,prob_key2_greenRoom/2,prob_key2_redRoom/2,prob_key2_redRoom/2),k=1)
            k2_index = k2_index[0]
            self.keys2[k2_index].in_map = True
            if (c_index*2)+1==k2_index or c_index*2==k2_index:
                cookie_key2_concide = True
            else:
                cookie_key2_concide = False

        
        # print(f"Interacting: Cookie: {self.cookies[c_index].i,self.cookies[c_index].j}\nkey1: {self.keys1[k1_index].i,self.keys1[k1_index].j}\nkey2: {self.keys2[k2_index].i,self.keys2[k2_index].j}")
        return True

    def add_cookies(self, cookies):
        self.cookies = cookies
    
    def add_keys1(self, keys1):
        self.keys1 = keys1
    
    def add_keys2(self, keys2):
        self.keys2 = keys2

    def add_doors1(self, doors1):
        self.doors1 = doors1

    def add_doors2(self, doors2):
        self.doors2 = doors2

    def __str__(self):
        return "e"


class FirstDoor(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True

    def interact(self, agent, action):
        if self.in_map and agent.has_key1:
            agent.has_key1 = False
            self.in_map = False
            agent.door1_unlock = True
        return not self.in_map

    def __str__(self):
        if self.in_map:
            return "f"
        return " "
    
class SecondDoor(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True

    def interact(self, agent, action):
        if self.in_map and agent.has_key2:
            agent.has_key2 = False
            self.in_map = False
            agent.door2_unlock = True
        return not self.in_map

    def __str__(self):
        if self.in_map:
            return "g"
        return " "
    
class FirstKey(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True

    def interact(self, agent, action):
        if self.in_map and not agent.has_key2:
            agent.has_key1 = True
            self.in_map = False        
        return True

    def __str__(self):
        if self.in_map:
            return "h"
        return " "
    
class SecondKey(Entity):
    def __init__(self,i,j,k=0):
        super().__init__(i,j,k=0)
        self.in_map = True

    def interact(self, agent, action):
        if self.in_map and not agent.has_key1:
            agent.has_key2 = True
            self.in_map = False        
        return True

    def __str__(self):
        if self.in_map:
            return "i"
        return " "




"""
Enum with the actions that the agent can execute
"""
class Actions(Enum):
    up    = 0 # move up
    right = 1 # move right
    down  = 2 # move down
    left  = 3 # move left