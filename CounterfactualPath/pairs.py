from itertools import combinations
import itertools as it
import random
import numpy as np
from GridWorld import GridWorld 
import Functions

# initializing list
test_list = [0,1,2]
 
# printing original list
#print("The original list : " + str(test_list))
 
# All possible pairs in List
# Using combinations()

res = [item for item in combinations(test_list, 2)]
# printing result
#print('res',res)
#print("All possible pairs : " + str(res))
res_1=[]
for i in res:
    if i[0]!=i[1]:
       res_1.append((i[1],i[0]))
for i in res_1:
    res.append(i)

for i in test_list:
    res.append((i,i))
#print(res)    

for i in res:
    if ((i == (0,0)) or (i==(0,2)) or (i==(2,0)) or (i==(2,2))):
        res.remove(i)


res2 =res
for i in range(10):
    l =random.choice(res)
    res2.append(l)
           
list =[]

for i in range(50):
    l = random.sample(res, k=5)
    if l not in list:
     list.append(l)
#print('list',list)

#def fittness(self, population):


cookie = np.random.uniform(low=0.0, high=1.0, size=None)
key = np.random.uniform(low=0.0, high=1.0, size=None)
if cookie <= 0.8: GOAL_POINT1 = (2,1)
else: GOAL_POINT1 = random.choice([(1,2),(0, 1)])
  
if key <= 0.7: GOAL_POINT2 = (1,2)
elif 0.7<key<=0.8: GOAL_POINT2 = (2,1) 
else: GOAL_POINT2 = (0,1)



#GOAL_POINT1 = (2,1)
#GOAL_POINT2 = (2,1)
def countX(lst, x):
    count = 0
    for ele in lst:
        if (ele == x):
            count = count + 1
    return count
 

def fitness(path,GOAL_POINT1,GOAL_POINT2):
    P=np.zeros(len(path))
    for i in path:
        
        if GOAL_POINT1 == (2,1) and GOAL_POINT2 == (2,1):
            if (2,1) in i: 
                ocu = countX(i,(2,1))
                P[i] = (1/ocu)*(1/ocu)
            else: P[i]=0
                
        elif GOAL_POINT1 == (2,1) and GOAL_POINT2 == (1,2):     

                if (2,1) in i: 
                 ocu1 = countX(i,(2,1))
                 p1 = 1/ocu1
                else: p1 = 0   
                if (1,2) in i: 
                    ocu2 = countX(i,(1,2))
                    p2 = 1/ocu2
                else: p2 = 0   
                P[i] = p1*p2     
        elif GOAL_POINT1 == (2,1) and GOAL_POINT2 == (0,1):
                
                if (2,1) in i: 
                 ocu1 = countX(i,(2,1))
                 p1 = 1/ocu1
                else: p1 = 0   
                if (0,1) in i: 
                    ocu2 = countX(i,(0,1))
                    p2 = 1/ocu2
                else: p2 = 0   
                P[i] = p1*p2    
        elif GOAL_POINT1 == (1,2) and GOAL_POINT2 == (2,1):    
                
                if (1,2) in i: 
                 ocu1 = countX(i,(1,2))
                 p1 = 1/ocu1
                else: p1 = 0   
                if (2,1) in i: 
                    ocu2 = countX(i,(2,1))
                    p2 = 1/ocu2
                else: p2 = 0   
                P[i] = p1*p2 
        elif GOAL_POINT1 == (1,2) and GOAL_POINT2 == (1,2):    
            if (1,2) in i: 
                ocu = countX(i,(1,2))
                P[i] = (1/ocu)*(1/ocu)
            else: P[i]=0
        elif GOAL_POINT1 == (1,2) and GOAL_POINT2 == (0,1):    
                
                if (1,2) in i: 
                 ocu1 = countX(i,(1,2))
                 p1 = 1/ocu1
                else: p1 = 0   
                if (0,1) in i: 
                    ocu2 = countX(i,(0,1))
                    p2 = 1/ocu2
                else: p2 = 0   
                P[i] = p1*p2           
        elif GOAL_POINT1 == (0,1) and GOAL_POINT2 == (2,1):    
                
                if (0,1) in i: 
                 ocu1 = countX(i,(0,1))
                 p1 = 1/ocu1
                else: p1 = 0   
                if (2,1) in i: 
                    ocu2 = countX(i,(2,1))
                    p2 = 1/ocu2
                else: p2 = 0   
                P[i] = p1*p2 
        elif GOAL_POINT1 == (0,1) and GOAL_POINT2 == (1,2):    
                
                if (0,1) in i: 
                 ocu1 = countX(i,(0,1))
                 p1 = 1/ocu1
                else: p1 = 0   
                if (1,2) in i: 
                    ocu2 = countX(i,(1,2))
                    p2 = 1/ocu2
                else: p2 = 0   
                P[i] = p1*p2  
        elif GOAL_POINT1 == (0,1) and GOAL_POINT2 == (0,1):    
            if (1,2) in i: 
                ocu = countX(i,(1,2))
                P[i] = (1/ocu)*(1/ocu)
            else: P[i]=0   
        else: raise Exception("This combination is not implemented")
    return P

list2 =[]
counter= 0
#for i in P:
#     if i>0.25: list2.append(list[counter]) 
#     counter += counter


# Crossover functions to generate hybrid paths
def crossover(path1_tot,path2_tot):
    return_list = []
    random.shuffle(path1_tot)
    mid = int(len(path1_tot) / 2)
    list1 = path1_tot[:mid]
    list2 = path1_tot[mid:]
    for i in range(min(len(list1), len(list2))):
        path1 = list1[i]
        path2 = list2[i]
        common_nodes = []
        for node in path1:
            if node in path2:
                common_nodes.append(node)
        if len(common_nodes) > 0:
            random_common_node = random.choice(common_nodes)
            index1 = path1.index(random_common_node)
            index2 = path2.index(random_common_node)
            subpart1 = path1[:index1]
            subpart2 = path2[:index2]
            subpart3 = path1[index1:]
            subpart4 = path2[index2:]
            if len(subpart1) < len(subpart2):
                child1 = subpart1
            else:
                child1 = subpart2
            if len(subpart3) < len(subpart4):
                child1.extend(subpart3)
            else:
                child1.extend(subpart4)
            return_list.append(child1)
    #return_list.extend(path1_tot)
    path1_tot[0:len(return_list)] = return_list
    print('llll', len(path1_tot))
    return_list1 = []
    random.shuffle(path2_tot)
    mid2 = int(len(path2_tot) / 2)
    list3 = path2_tot[:mid2]
    list4 = path2_tot[mid2:]
    for i in range(min(len(list3), len(list4))):
        path3 = list3[i]
        path4 = list4[i]
        common_nodes1 = []
        for node in path3:
            if node in path4:
                common_nodes1.append(node)
        if len(common_nodes1) > 0:
            random_common_node1 = random.choice(common_nodes1)
            index3 = path3.index(random_common_node1)
            index4 = path4.index(random_common_node1)
            subpart11 = path3[:index3]
            subpart22 = path4[:index4]
            subpart33 = path3[index3:]
            subpart44 = path4[index4:]
            if len(subpart11) < len(subpart22):
                child11 = subpart11
            else:
                child11 = subpart22
            if len(subpart33) < len(subpart44):
                child11.extend(subpart33)
            else:
                child11.extend(subpart44)
            return_list1.append(child11)
    #return_list1.extend(path2_tot)
    path2_tot[0:len(return_list1)] = return_list1
    path =[]

    if len(path1_tot) == len(path2_tot):
       for i in range(len(path1_tot)):

           if path1_tot[i] == path2_tot[i]:
              path_dummy = path1_tot[i]
              b = path1_tot[i][-1]
              path_dummy.append(b)
              path.append(path_dummy)
           else:
               path_dummy = path2_tot[i][:-1]
               path_dummy2 = path1_tot[i]
               path_dummy2.extend(path_dummy)
               path.append(path_dummy2)  
    else:  raise Exception("There is sth wrong.")     
    return path1_tot, path2_tot, path, len(path1_tot)


grid_world = GridWorld(3, 3)
Functions.creat_cookie_domain_obstacle(grid_world)
grid_world.scan_grid_and_generate_graph()

# Random Path Generation Function. This take input of gridworld and the key node to start the randomness
x = [(1,2),(0, 1),(2,1)]





# Mutation function to mutate paths generated by cross over
def mutation(grid_world, path1_tot,path2_tot,path):
    count = len(path1_tot)
    sample1 = random.sample(path1_tot, count)
    p1_list= []
    for list1 in sample1:
        p1_list.append(list1[2])
    random.shuffle(p1_list) 
    p1_list2 = []   
    for i in range(len(sample1)):
        p1 = random.choice(p1_list)
        mutated1 = grid_world.get_random_path((grid_world.start_x, grid_world.start_y), p1)
        mutated1.append((grid_world.start_x, grid_world.start_y))
        mutated1 = mutated1[::-1]
        mutated1 = mutated1[:-1]
        path1_tot.append(mutated1)
        p1_list2.append(p1)
    sample2 = random.sample(path2_tot, count) 
    p2_list= []
    for list2 in sample2:
        p2_list.append(list2[-1])
    random.shuffle(p2_list) 
    count = 0
    for j in range(len(sample2)):
        p2 = random.choice(p2_list)
        mutated1 = grid_world.get_random_path(p1_list2[count], p2)
        mutated1.append((grid_world.start_x, grid_world.start_y))
        mutated1 = mutated1[::-1]
        mutated1 = mutated1[:-1]
        path1_tot.append(mutated1)   
        count += count
    path =[]
    path_dummy=[]
    if len(sample1) == len(sample2):
       for i in range(len(sample1)):
          
           if path1_tot[i] == path2_tot[i]:
              path_dummy = path1_tot
              path_dummy.extend(path1_tot[i][-1])
              path.append(path_dummy)
           else:
               path_dummy = path2_tot[:-1]
               path.append(path1_tot.extend(path_dummy))  
    else:  raise Exception("There is sth wrong.")          
    return path1_tot,path2_tot,path




def generate_population(goal_array,pop_size):
    path =[]
    path1_tot= []
    path2_tot= []
    for i in range(pop_size):
        p1 = random.choice(goal_array)
        path1 = grid_world.get_random_path((grid_world.start_x, grid_world.start_y), p1)
        path1.append((grid_world.start_x, grid_world.start_y))
        path1 = path1[::-1]
        path1 = path1[:-1]
        path1_tot.append(path1)
        p2 = random.choice(goal_array)
        if p2 == p1:
            path2 = path1
            path2.append(p1)
            path.append(path2)
            path2_tot.append(path2)
        else: 
            path_dummy = []
            path2 = grid_world.get_random_path(p1, p2)
            path2.append(p1)
            path2 = path2[::-1]
            path2 = path2[:-1]
            path2_tot.append(path2)
            path_dummy = path1
            for j in path2[1:]:
                path_dummy.append(j) 
            path.append(path_dummy)
    return path1_tot,path2_tot, path


goal_array = [(1,2),(0, 1),(2,1)]
pop_size = 100

[a,b,path]=generate_population(goal_array,pop_size)

#print('aaaa',a)
#print('bbbb',b)
#print('cccc',a)

#[e,f,g,i]=crossover(a,b)
#[e,f,g]= mutation(grid_world,a,b,c)

#def select(fitness,path):
#    idx = np.random.choice(np.arange(pop_size), size=pop_size, replace=True, p=fitness/fitness.sum())
#    print('idx',idx)
#    print('pop',path[idx])
#    return path[idx]

def select(P,path):
    selected_pop =[]
    counter= 0
    for i in P:
     if i>0.25: selected_pop.append(path[counter]) 
     counter += counter
    path1_tot = []
    path2_tot = [] 
    if not selected_pop: 
       for i in path:
        if len(i)==4: path1_tot.append(i[-1]),  path2_tot.append(i[-1])
        elif len(i)==5: path1_tot.append(i[:3]), path2_tot.append(i[2:])
        else: raise Exception("There is somthing wrong.")
       return path1_tot,path2_tot, path
    else:
       for i in selected_pop:
        if len(i)==4: path1_tot.append(i[-1]),  path2_tot.append(i[-1])
        elif len(i)==5: path1_tot.append(i[:3]), path2_tot.append(i[2:])
        else: raise Exception("There is somthing wrong.")
       return path1_tot,path2_tot, selected_pop 

print('ppppppppppppppp\n',path)
print('Goal1', GOAL_POINT1)
print('Goal2', GOAL_POINT1)
fff = fitness(path,GOAL_POINT1,GOAL_POINT2)
print('prpva',fff)
print('sizef',len(fff))

[a,b,c] = select(fff,path)
print('a\n',a)

print('b\n',b)

print('c\n',c)
