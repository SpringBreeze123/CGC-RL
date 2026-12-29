if __name__ == '__main__':
    # This is a terrible hack just to be able to execute this file directly
    import sys
    sys.path.insert(0, '../')

from worlds.game_objects import *
from worlds.grid_world import GridWorldParams, GridWorld, run_human_agent
import random, math, os
import numpy as np


class KeysWorld(GridWorld):

    def __init__(self, params):
        super().__init__(params)

    def _get_reward_and_gameover(self):
        # returns the reward and whether the game is over
        if "C" in self.get_events():
            return 1, True
        return 0, False

    def get_events(self):
        """
        Returns the string with the propositions that are True in this state
        """
        ret = "" 

        # adding the id of the current room
        i,j = self.agent.i, self.agent.j
        room_agent = self._get_room(i,j)
        ret += str(room_agent)

        if self.agent.is_carrying_key1():
            ret += "H" # means that the agent is carrying the First key
        
        if self.agent.is_carrying_key2():
            ret += "I" # means that the agent is carrying the Second key

        if self.agent.is_door1_unlock():
            ret += "F"
        
        if self.agent.is_door2_unlock():
            ret += "G"

        for k1 in self.keys1:
            if k1.in_map and room_agent == self._get_room(k1.i,k1.j):
                ret += "h" # means that the agent is at the same room than a First key
        
        for k2 in self.keys2:
            if k2.in_map and room_agent == self._get_room(k2.i,k2.j):
                ret += "i" # means that the agent is at the same room than a Second key

        # for d1 in self.doors1:
        #     if d1.in_map and room_agent == self._get_room(d1.i,d1.j):
        #         ret += "f" # means that the agent is at the same room than a door

        # for d2 in self.doors2:
        #     if d2.in_map and room_agent == self._get_room(d2.i,d2.j):
        #         ret += "g" # means that the agent is at the same room than a door

        for o in self.cookies + [self.button]+self.doors1+self.doors2:
            # print(o)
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
        return "01234hifgecHIFGEC"

    def get_map_classes(self):
        """
        Returns the string with all the classes of objects that are part of this domain
        """
        return "cefghi"

    # def _get_features_pos_and_dims(self):
    #     a = self.agent
    #     room_agent = self._get_room(a.i, a.j)
        
    #     # adding position of the agent
    #     dims = [self.max_i, self.max_j]
    #     pos  = [a.i, a.j]

    #     # adding whether it has the key
    #     dims.append(2)
    #     pos.append(int(a.is_carrying_key()))
        
    #     # adding whether there are keys in the current room
    #     no_keys = True
    #     for k in self.keys:
    #         if room_agent == self._get_room(k.i,k.j):
    #             dims.append(2)
    #             pos.append(int(k.in_map))
    #             no_keys = False
    #     if no_keys:
    #         dims.extend([2,2])
    #         pos.extend([0,0])            
        
    #     # adding whether there are doors in the current room
    #     for d in self.doors:
    #         dims.append(2)
    #         pos.append(int(d.in_map and room_agent == self._get_room(d.i,d.j))) 
        
    #     return pos, dims

    def _load_map(self, file_map):
        # loading a map from the set of possible maps
        super()._load_map(file_map)

        # adding problem-specific attributes
        self.cookies = []
        self.keys1 = []
        self.doors1 = []
        self.keys2 = []
        self.doors2 = []

        for row in self.map:
            for obj in row:
                if str(obj) == 'e': self.button = obj
                if str(obj) == 'c': self.cookies.append(obj)
                if str(obj) == 'f': self.doors1.append(obj)
                if str(obj) == 'g': self.doors2.append(obj) 
                if str(obj) == 'h': self.keys1.append(obj)
                if str(obj) == 'i': self.keys2.append(obj)

        all_objects = [self.cookies, self.keys1, self.keys2, self.doors1, self.doors2]
        # initially, there are no obejects in the environment
        for object_type in all_objects:
            for obj_individual in object_type:
                obj_individual.in_map = False

        # adding the cookies to the button
        self.button.add_cookies(self.cookies)
        # adding the Firstkey to the button
        self.button.add_keys1(self.keys1)
        # adding the SecondKeys to the button
        self.button.add_keys2(self.keys2)
        # adding the FirstDoor to the button
        self.button.add_doors1(self.doors1)
        # adding the cookies to the button
        self.button.add_doors2(self.doors2)
        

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

        # open a door
        if self.agent.is_carrying_key():
            if room_agent in [0,2]: 
                return self._go_to_room(1)
            if room_agent == 1: 
                return self._go_to_room(3)
            if i < 8: return Actions.down
            if i > 8: return Actions.up
            return Actions.right


        # go from R3 to R1
        if u in [0,1,2,3,4,5]:
            if room_agent == 3: 
                return self._go_to_room(1)

        # go from R1 to R0 or R2
        if u in [0,1]:
            if room_agent == 1: 
                if i > 8: return self._go_to_room(2)
                return self._go_to_room(0)

        # go from (R1 and R2) to R0
        if u in [2,5]:
            if room_agent == 2: 
                return self._go_to_room(1)
            if room_agent == 1: 
                return self._go_to_room(0)

        # go from (R1 and R0) to R2
        if u in [3,4]:
            if room_agent == 0: 
                return self._go_to_room(1)
            if room_agent == 1: 
                return self._go_to_room(2)

        # pick up the closer key
        if u in [1,2,3,4,5]:
            keys = [(abs(k.i-i) + abs(k.j-j) + 0.0001*random.random(), k) for k in self.keys if k.in_map]
            keys.sort()
            k = keys[0][1]
            if i < k.i: return Actions.down
            if i > k.i: return Actions.up
            if j < k.j: return Actions.right
            if j > k.j: return Actions.left

        # go to G
        if u == 6:
            if room_agent in [0,2]: 
                return self._go_to_room(1)
            if room_agent == 1: 
                return self._go_to_room(3)
            if j == 12: return Actions.right
            if j == 13: return Actions.up
            if i < 8: return Actions.down
            if i > 8: return Actions.up
            return Actions.right

        return None

    def get_perfect_rm(self):
        # NOTE: This is used for debugging purposes and to compute the expected reward of an optimal policy
        delta_u = {}

        delta_u[(0, '0k')]=1
        delta_u[(0, '2k')]=1
        delta_u[(0, '0kk')]=2
        delta_u[(0, '2')]=2
        delta_u[(0, '2kk')]=3
        delta_u[(0, '0')]=3
        delta_u[(1, '0*')]=4
        delta_u[(1, '2*')]=5
        delta_u[(2, '0*k')]=5
        delta_u[(3, '2*k')]=4
        delta_u[(4, '2*')]=6
        delta_u[(5, '0*')]=6
        return delta_u

# This code allow to play a game (for debugging purposes)
if __name__ == '__main__':
    game_type = "keysworld"
    file_map = "../../maps/2-keys.txt"
    max_time = 5000
    num_total_steps = 1000000
    num_steps = 0

    traces = []
    params = GridWorldParams(game_type, file_map, 0)
    while num_steps < num_total_steps:
        game = KeysWorld(params)
        reward,steps,trace = run_human_agent(game, max_time)
        num_steps += steps