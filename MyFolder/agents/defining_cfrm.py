import random, time
from reward_machines.reward_machine import RewardMachine
from agents.dqn import DQN
from agents.qrm import QRM
from agents.learning_parameters import LearningParameters
from agents.learning_utils import save_results
from worlds.game import Game
from reward_machines.reward_functions import *
from itertools import permutations

def CookieWorld_CFRM(env, lp):
    delta_u = env.get_perfect_rm() # Transition information
    U = [0,1,2,3,4,5] # List of machine states

    # Initializing the reward function to all the possible combination of transition to zero
    U_max = lp.rm_u_max
    state_r = [EmpiricalRewardFunction() for _ in range(U_max)] 
    # # Get all combinations of events
    max_len = 3
    all_eventsList = env.get_all_events()
    possible_events = []
    for i in range(1,max_len+1):
        temp = permutations(all_eventsList,i)
        possible_events.append(temp)
    
    # save all combinations in one list
    all_possible_events = []
    for i in range(len(possible_events)):
        for j in possible_events[i]:
            temp = ''.join(j)
            all_possible_events.append(temp)
    # print(all_possible_events)
    
    for i in range(len(state_r)):
        for j in range(len(all_possible_events)):
            state_r[i].add_observed_reward(all_possible_events[j], 0)
            # print(f"event: {all_possible_events[j]}; state: {state_r[i].reward_sum[all_possible_events[j]]}")


    # Given potential values to the state
    state_potential = {}
    state_potential[0] = 0
    state_potential[1] = 0
    state_potential[2] = 1
    state_potential[3] = 0
    state_potential[4] = 1
    state_potential[5] = 10

    # Initialize the reward machine with zero rewards
    cf_rm = RewardMachine(lp.rm_u_max, lp.rm_preprocess, lp.rm_tabu_size, lp.rm_workers, lp.rm_lr_steps, env.get_perfect_rm(), lp.use_perfect_rm,U,delta_u, state_r, state_potential)

    # Changing the reward based on potential values of state 
    # going to green room reward

    # Reward for getting the cookie
    # Right now the rewards are hand crafted and not using the potential values define above
    # In future we need to use the potential value to shape the reward
    cf_rm.state_r[4].reward_sum['1C'] = 10
    cf_rm.state_r[4].reward_sum['0C'] = 10
    cf_rm.state_r[4].reward_sum['2C'] = 10
    
    nav_greenRoom_reward = lp.gamma*(1-0)
    nav_RedRoom_reward = lp.gamma*(1-0)
    print(f"Nav reward: Green:{nav_greenRoom_reward}; Red:{nav_RedRoom_reward}")
    # Reward to go in the green room
    cf_rm.state_r[1].reward_sum['2'] = nav_greenRoom_reward
    cf_rm.state_r[1].reward_sum['2kc'] = nav_greenRoom_reward
    cf_rm.state_r[1].reward_sum['2ck'] = nav_greenRoom_reward
    cf_rm.state_r[1].reward_sum['2k'] = nav_greenRoom_reward
    cf_rm.state_r[1].reward_sum['2c'] = nav_greenRoom_reward

    # # Reward to go in the red room
    cf_rm.state_r[3].reward_sum['1'] = nav_RedRoom_reward
    cf_rm.state_r[3].reward_sum['1kc'] = nav_RedRoom_reward
    cf_rm.state_r[3].reward_sum['1ck'] = nav_RedRoom_reward
    cf_rm.state_r[3].reward_sum['1k'] = nav_RedRoom_reward
    cf_rm.state_r[3].reward_sum['1c'] = nav_RedRoom_reward

    # Add the terminal observation; As it will decide the done variable
    cf_rm.add_terminal_observations("1C")
    cf_rm.add_terminal_observations("0C")
    cf_rm.add_terminal_observations("2C")
    
    return cf_rm

def KeysWorld_CFRM(env, lp):

    U = [0,1,2,3,4,5,6,7,8,9,10] # List of machine states

    # Initializing the reward function to all the possible combination of transition to zero
    U_max = lp.rm_u_max
    state_r = [EmpiricalRewardFunction() for _ in range(U_max)] 
    room_events = ['0','1','2','3','4']
    carry_key1_events = ['', 'H']
    carry_key2_events = ['', 'I']
    door1_unlock_events = ['', 'F']
    door2_unlock_envents = ['', 'G']
    see_key1_events = ['', 'h']
    see_key2_events = ['', 'i']
    eat_cookie_events = ['', 'c', 'C']
    pressButton_events = ['', 'e', 'E']
    see_door1_events = ['', 'f']
    see_door2_events = ['', 'g']
    all_final_events = []
    
    for re in room_events:
        for ck1 in carry_key1_events:
            for ck2 in carry_key2_events:
                for d1u in door1_unlock_events:
                    for d2u in door2_unlock_envents:
                        for sk1 in see_key1_events:
                            for sk2 in see_key2_events:
                                for eatc in eat_cookie_events:
                                    for pb in pressButton_events:
                                        for sd1 in see_door1_events:
                                            for sd2 in see_door2_events:
                                                temp = re + ck1+ck2+d1u+d2u+sk1+sk2+eatc+pb+sd1+sd2
                                                all_final_events.append(temp)
                                                print(temp)

    for i in range(len(state_r)):
        for j in range(len(all_final_events)):
            state_r[i].add_observed_reward(all_final_events[j], 0)
            # print(f"event: {all_possible_events[j]}; state: {state_r[i].reward_sum[all_possible_events[j]]}")

    # Get labels for each task
    green_room_labels = []
    blue_room_labels = []
    red_room_labels = []
    pressButton_labels = []
    getkey1_labels = []
    getkey2_labels = []
    unlockDoor1_labels = []
    unlockDoor2_labels = []
    eatCookie_labels = []

    for i in range(len(all_final_events)):
        if '2' in all_final_events[i]:
            green_room_labels.append(all_final_events[i])
        if '1' in all_final_events[i]:
            red_room_labels.append(all_final_events[i])
        if '0' in all_final_events[i]:
            blue_room_labels.append(all_final_events[i])
        if 'H' in all_final_events[i]:
            getkey1_labels.append(all_final_events[i])
        if 'I' in all_final_events[i]:
            getkey2_labels.append(all_final_events[i])
        if 'E' in all_final_events[i]:
            pressButton_labels.append(all_final_events[i])
        if 'F' in all_final_events[i]:
            unlockDoor1_labels.append(all_final_events[i])
        if 'G' in all_final_events[i]:
            unlockDoor2_labels.append(all_final_events[i])
        if 'C' in all_final_events[i]:
            eatCookie_labels.append(all_final_events[i])

    ##################### Setting the transition function #########################
    delta_u = {} # Transition information
    
    # Press button
    for label in pressButton_labels:
        delta_u[(0, label)] = 1
    # Reach Green Room
    for label in green_room_labels:
        delta_u[(1, label)] = 2
    # Get key 1
    for label in getkey1_labels:
        delta_u[(2, label)] = 3
    # Reach Red Room
    for label in red_room_labels:
        delta_u[(3, label)] = 4
    # Unlock Door 1
    for label in unlockDoor1_labels:
        delta_u[(4, label)] = 5
    # Reach Blue Room
    for label in blue_room_labels:
        delta_u[(5,label)] = 6
    # Get the second key
    for label in getkey2_labels:
        delta_u[(6,label)] = 7
    # Reach Red Room
    for label in red_room_labels:
        delta_u[(7,label)] = 8
    # Unlock Door 2
    for label in unlockDoor2_labels:
        delta_u[(8, label)] = 9
    # eat the cookie
    for label in eatCookie_labels:
        delta_u[(9,label)] = 10
    
    ###############################################################################


    # Given potential values to the state
    #NOTE: I am not using it so it is same as cookie world
    state_potential = {}
    state_potential[0] = 0
    state_potential[1] = 0
    state_potential[2] = 1
    state_potential[3] = 0
    state_potential[4] = 1
    state_potential[5] = 10

    # Initialize the reward machine with zero rewards
    cf_rm = RewardMachine(lp.rm_u_max, lp.rm_preprocess, lp.rm_tabu_size, lp.rm_workers, lp.rm_lr_steps, env.get_perfect_rm(), lp.use_perfect_rm,U,delta_u, state_r, state_potential)

    # Changing the reward based on potential values of state 

    #################### Setting Reward transition function ######### ###############
    # Right now the rewards are hand crafted and not using the potential values define above
    # In future we need to use the potential value to shape the reward
    
    
    
    # Define the reward transition function
    # The reward function is based on potential values which is 0 or 1
    nav_greenRoom_reward = lp.gamma*(2-0)
    nav_redRoom_reward = lp.gamma*(2-0)
    nav_blueRoom_reward = lp.gamma*(2-0)
    eating_cookie_reward = 10
    print(f"Nav reward: Green:{nav_greenRoom_reward}; Red:{nav_redRoom_reward}; Blue:{nav_blueRoom_reward}")

    # Green room: Navigation reward
    for label in green_room_labels:
        cf_rm.state_r[1].reward_sum[label] = nav_greenRoom_reward
    
    # Red room: Navigation reward
    for label in red_room_labels:
        cf_rm.state_r[3].reward_sum[label] = nav_redRoom_reward

    # Blue room: Navigation reward
    for label in blue_room_labels:
        cf_rm.state_r[5].reward_sum[label] = nav_blueRoom_reward

    # Red room: Navigation reward
    for label in red_room_labels:
        cf_rm.state_r[7].reward_sum[label] = nav_redRoom_reward

    # Eat the cookie reward
    for label in eatCookie_labels:
        cf_rm.state_r[9].reward_sum[label] = eating_cookie_reward

    # Add the terminal observation; As it will decide the done variable
    cf_rm.add_terminal_observations("1C")
    cf_rm.add_terminal_observations("0C")
    cf_rm.add_terminal_observations("2C")
    #########################################################################
    print("Done")
    return cf_rm