if __name__ == '__main__':
    # This is a terrible hack just to be able to execute this file directly
    import sys
    sys.path.insert(0, '../')

from worlds.game_objects import *
from worlds.grid_world import GridWorldParams, GridWorld, run_human_agent
import random, math, os
import numpy as np

class CookieWorld(GridWorld):

    def __init__(self, params):
        super().__init__(params)
        self.buttonpressed = False
        self.keyCollected = False
        self.CookieCollected = False

    def _get_reward_and_gameover(self):
        # returns the reward and whether the game is over
        # NOTE: This domain has no game over
        if "B" in self.get_events():
            self.buttonpressed = True
            self.keyCollected = False
            self.CookieCollected = False
        if "K" in self.get_events():
            self.keyCollected = True
        if "C" in self.get_events():
            self.CookieCollected = True
        
        if self.buttonpressed:
            if self.keyCollected and self.CookieCollected:
                self.buttonpressed = False
                # print(f"reward 1")
                return 1, True
            elif self.CookieCollected and (not self.keyCollected):
                self.buttonpressed = False
                # print(f"reward 0 and cookie first")
                return 0, False
        # print(f"reward 0")
        return 0, False


        # if "C" in self.get_events():
        #     print(f"reward: 1")
        #     return 1, False 
        # print(f"reward: 0")
        # return 0, False

    def get_events(self):
        """
        Returns the string with the propositions that are True in this state
        """
        ret = "" 

        # adding the room
        i,j = self.agent.i, self.agent.j
        room_agent = self._get_room(i,j)
        ret += str(room_agent)

        # adding the cookies and button
        for o in self.cookies + self.keys + [self.button]:
            if room_agent == self._get_room(o.i,o.j):
                e_pos = str(o)
                if e_pos != " ":
                    if o.idem_position(i,j):
                        e_pos = e_pos.upper() # the agent is at the same location than the object
                    ret += e_pos
        # print(f"ret: {ret}")
        return ret

    def get_all_events(self):
        """
        Returns a string with all the possible events that may occur in the environment
        """
        return "01234bckBCK"

    def get_map_classes(self):
        """
        Returns the string with all the classes of objects that are part of this domain
        """
        return "bck"

    # def _get_features_pos_and_dims(self):
    #     a = self.agent
    #     room_agent = self._get_room(a.i, a.j)
        
    #     # adding position of the agent
    #     dims = [self.max_i, self.max_j]
    #     pos  = [a.i, a.j]

    #     # adding the cookies
    #     no_cookies = True
    #     for c in self.cookies:
    #         if room_agent == self._get_room(c.i,c.j):
    #             dims.append(2)
    #             pos.append(int(c.in_map))
    #             no_cookies = False
    #     if no_cookies:
    #         dims.extend([2,2])
    #         pos.extend([0,0]) 

    #     # adding the Keys
    #     # no_keys = True
    #     # for k in self.keys:
    #     #     if room_agent == self._get_room(k.i,k.j):
    #     #         dims.append(2)
    #     #         pos.append(int(k.in_map))
    #     #         no_keys = False
    #     # if no_keys:
    #     #     dims.extend([2,2])
    #     #     pos.extend([0,0]) 

    #     return pos, dims
    
    
    def getCookieAndKeyLocation(self):
        # return the exact location of cookie ans key
        cookieLoc = [-1, -1]
        keyLoc = [-1, -1]

        for c in self.cookies:
            if c.in_map:
                cookieLoc = [c.i, c.j]
        
        for k in self.keys:
            if k.in_map:
                keyLoc = [k.i, k.j]
            
        return cookieLoc, keyLoc
    
    
    def getCookieAndKeyRoom(self):
        # return the room of cookie ans key
        cLoc, kLoc = self.getCookieAndKeyLocation()
        # print(f"{cLoc}; {kLoc}")
        if len(cLoc)==0:
            cRoom = -1
        else:
            cRoom = self._get_room(cLoc[0], cLoc[1])

        if len(kLoc)==0:
            kRoom = -1
        else:
            kRoom = self._get_room(kLoc[0], kLoc[1])

        return cRoom, kRoom 
           

    def _load_map(self, file_map):
        # loading a map from the set of possible maps
        super()._load_map(file_map)

        # adding problem-specific attributes
        self.cookies = []
        self.keys = []

        for row in self.map:
            for obj in row:
                if str(obj) == 'b': self.button = obj
                if str(obj) == 'c': self.cookies.append(obj)
                if str(obj) == 'k': self.keys.append(obj)
                
        # initially, there are no cookies
        for c in self.cookies:
            c.in_map = False
        # adding the cookies to the button
        self.button.add_cookies(self.cookies)

        # initially, there are no keys
        for k in self.keys:
            k.in_map = False
        # adding the keys to the button
        self.button.add_keys(self.keys)

    def get_optimal_action(self):
        # NOTE: This is used for debugging purposes and to compute the expected reward of an optimal policy
        """
        R0: north
        R1: hallway
        R2: south
        R3: East
        """
        u = self.u
        i,j = self.agent.i, self.agent.j
        room_agent  = self._get_room(i,j)
        if u == 0:
            if room_agent in [0,2]: return self._go_to_room(1)
            if room_agent == 1: return self._go_to_room(3)
            # press the buttom
            if i < 8: return Actions.down
            if i > 8: return Actions.up
            return Actions.right
        if u == 1:
            # look for a cookie
            if room_agent == 3: 
                return self._go_to_room(1)
            if room_agent == 1: 
                if i > 8: return self._go_to_room(2)
                return self._go_to_room(0)
            assert False, "ERROR2"            
        # States 2 and 3 must go to the hallway from u=3
        if room_agent == 3: 
            return self._go_to_room(1)

        if u == 2:
            # cookie at room 0
            if room_agent == 1: return self._go_to_room(0)
            if room_agent == 2: return self._go_to_room(1)

        if u == 3:
            # cookie at room 2
            if room_agent == 1: return self._go_to_room(2)
            if room_agent == 0: return self._go_to_room(1)

        # go to cookie
        c = [c for c in self.cookies if c.in_map][0]
        if i < c.i: return Actions.down
        if i > c.i: return Actions.up
        if j < c.j: return Actions.right
        if j > c.j: return Actions.left
        
        assert False, "No action"

    
    # Transition if rm has only button object and other labels are only dependent on room number
    # def get_perfect_rm(self):
    #     # NOTE: This is used for debugging purposes and to compute the expected reward of an optimal policy
    #     delta_u = {}
    #     delta_u[(0, '3B')] = 1 # Transition to press the button
    #     delta_u[(1, '4')] = 2 # Go to corridor after pressing the button
    #     delta_u[(2, '2')]  = 3 # Transition to go to green room
    #     delta_u[(2, '2ck')]  = 3 # Transition to go to green room
    #     delta_u[(2, '2kc')]  = 3 # Transition to go to green room
    #     delta_u[(2, '2c')]  = 3 # Transition to go to green room
    #     delta_u[(2, '2k')]  = 3 # Transition to go to green room
    #     delta_u[(3, '4')]  = 4 # After eating the cookie go to corridor
    #     delta_u[(4, '1')]  = 5 # Transition to go to red room
    #     delta_u[(4, '1ck')]  = 5 # Transition to go to red room
    #     delta_u[(4, '1kc')]  = 5 # Transition to go to red room
    #     delta_u[(4, '1c')]  = 5 # Transition to go to red room
    #     delta_u[(4, '1k')]  = 5 # Transition to go to red room
    #     delta_u[(5, '3B')]  = 1 # Transition to go to red room
    #     return delta_u
    
    # Transition if rm has labels with objects
    def get_perfect_rm(self):
        # NOTE: This is used for debugging purposes and to compute the expected reward of an optimal policy
        delta_u = {}
        # 0 is the blue room
        # 1 is the red room
        # 2 is the green room
        # 3 is the yellow room
        # 4 is the corridor
        
        # 0 to 1
        # Transition to press the button
        delta_u[(0, '3B')] = 1 

        # 1 to 2
        # going to the green room
        delta_u[(1, '2')] = 2
        delta_u[(1, '2kc')] = 2
        delta_u[(1, '2ck')] = 2
        delta_u[(1, '2k')] = 2
        delta_u[(1, '2c')] = 2

        # 2 to 3
        # getting the key in the any room
        # Key in green room
        delta_u[(2, '2K')]  = 3
        delta_u[(2, '2cK')]  = 3
        delta_u[(2, '2Kc')]  = 3 
        # Key in the red room 
        delta_u[(2, '1K')]  = 3
        delta_u[(2, '1cK')]  = 3
        delta_u[(2, '1Kc')]  = 3 
        # Key in the blue room 
        delta_u[(2, '0K')]  = 3
        delta_u[(2, '0cK')]  = 3
        delta_u[(2, '0Kc')]  = 3 

        # 3 to 4
        # Going to the red room
        delta_u[(3, '1')] = 4
        delta_u[(3, '1kc')] = 4
        delta_u[(3, '1ck')] = 4
        delta_u[(3, '1k')] = 4
        delta_u[(3, '1c')] = 4

        # 4 to 5
        # getting the cookie in the red room
        delta_u[(4, '1C')] = 5
        delta_u[(4, '0C')] = 5
        delta_u[(4, '2C')] = 5

        # going back to state 1 if we press button in between
        # delta_u[(2, '3B')] = 1
        # delta_u[(3, '3B')] = 1
        # delta_u[(4, '3B')] = 1

        return delta_u

# This code allow to play a game (for debugging purposes)
if __name__ == '__main__':
    file_map = "../../maps/cookie.txt"
    game_type = "cookieworld"
    max_time = 5000
    num_total_steps = 1000000
    num_steps = 0

    params = GridWorldParams(game_type, file_map, 0)
    while num_steps < num_total_steps:
        game = CookieWorld(params)
        reward,steps,trace = run_human_agent(game, max_time)
        num_steps += steps