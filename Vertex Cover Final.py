#VERTEX COVER BRUTE FORCE
#GRAPH STORED AS ADJACENCY LIST

#CODED BY SYED MOHD ALI KAMIL

#IMPORTING MODULES
import pip

try:
    import networkx as nx
except:
    pip.main(['install', 'networkx'])
    import networkx as nx

try:
    import matplotlib.pyplot as plt
except:
    pip.main(['install', 'matplotlib'])
    import matplotlib.pyplot as plt

import math
import time
import random as rd
import copy
import csv


#INPUT GENERATOR

# - Opening Input and Output Files
inName1 = input("Please enter name of input file for n = 10 and m = 10(leave blank for 'input1.txt'):")
inName2 = input("Please enter name of input file for n = 10 and m = 20(leave blank for 'input2.txt'):")
inName3 = input("Please enter name of input file for n = 10 and m = 30(leave blank for 'input3.txt'):")
inName4 = input("Please enter name of input file for n = 10 and m = 40(leave blank for 'input4.txt'):")

outName = input("Please Enter The Name Of The Output File(leave blank for 'output.csv'):")
if(len(inName1) == 0):
    inName1 = "input1.txt"
if(len(inName2) == 0):
    inName2 = "input2.txt"
if(len(inName3) == 0):
    inName3 = "input3.txt"
if(len(inName4) == 0):
    inName4 = "input4.txt"

if(len(outName) == 0):
    outName = "output.csv"

fOut = open(outName, "w+")

# - Generating Input File if does not exist
generate = False
try:
    fIn1 = open(inName1, "r+")
    fIn2 = open(inName2, "r+")
    fIn3 = open(inName3, "r+")
    fIn4 = open(inName4, "r+")
except:
    print("\nNO SUCH INPUT FILES EXIST, GENERATING INPUT FILE...\n")
    fIn1 = open(inName1, "w+")
    fIn2 = open(inName2, "w+")
    fIn3 = open(inName3, "w+")
    fIn4 = open(inName4, "w+")
    generate = True

fIn = [fIn1, fIn2, fIn3, fIn4]

# - Function to generate a random Graph with |V| = n and |E| = m
def genGraph(n, m):
    vertices = list(range(1, n+1))
    aList = {}
    for i in range(1, n+1):
      aList[i] = []
    i = 0
    while i<m:
        u = rd.choice(vertices)
        tempList = copy.deepcopy(vertices)
        tempList.remove(u)
        for k in aList[u]:
            tempList.remove(k)
        if(len(tempList) == 0):
            continue
        v = rd.choice(tempList)
        i+=1
        aList[u].append(v)
        aList[v].append(u)
    return aList

if(generate):
    n = 10
    mSet = [10, 20, 30, 40]
    for f in range(len(fIn)):
        fIn[f].write(str(n)+"\n")
        fIn[f].write(str(mSet[f])+"\n")    
    graphs = []
    for m in mSet:
        graphs.append(genGraph(n, m))
    for g in range(len(graphs)):
        vertices = graphs[g].keys()
        for vertex in vertices:
            fIn[g].write(str(vertex)+" ")
            for value in graphs[g][vertex]:
                fIn[g].write(str(value)+" ")
            fIn[g].write("\n")
# - Reading Input File  
else:
    linesList = []
    for file in fIn:
        linesList.append(file.readlines())
    for lines in linesList:
        if(len(lines) == 0):
            print("\nINPUT FILE DOES NOT CONTAIN ANY DATA, DELETE IT TO GENERATE INPUT\n")
    else:
        graphs = []
        aList = {}
        n1 = int(linesList[0][0])
        n2 = int(linesList[1][0])
        n3 = int(linesList[2][0])
        n4 = int(linesList[3][0])
        mSet = []
        mSet.append(int(linesList[0][1]))
        mSet.append(int(linesList[1][1]))
        mSet.append(int(linesList[2][1]))
        mSet.append(int(linesList[3][1]))
        for g in range(len(mSet)):
            for lno in range(2, len(linesList[g])):
                line = [int(number) for number in linesList[g][lno].split()]
                aList[line[0]] = line[1::]
            graphs.append(aList)
            aList = {}

for file in fIn:
    file.close()


#FUNCTION DEFINATIONS

# - Function to display graph + Highlighting the vertex cover vertices.
def displayGraph(aList, solution, t):
    G = nx.Graph()
    G.add_nodes_from(aList.keys())
    E = edge(aList)
    G.add_edges_from(E)
    vLocation = {}
    V = list(G.nodes())
    gap = 2/(len(V))
    X = []
    temp = -1
    for i in range(int(len(V)/2)):
        X.append(temp+gap)
        X.append(temp+gap)
        temp+=2*gap
    Y = []
    for i in range(int(len(V))):
        if(i%2 == 0):
            Y.append(math.sqrt(1 - X[i]**2))
        else:
            Y.append(-1*Y[-1])
    for i in range(len(V)):
        vLocation[V[i]] = (X[i], Y[i])
    for i in range(len(V)):
        vLocation[V[i]] = (X[i], Y[i])
    pos = nx.spring_layout(G, pos=vLocation, fixed=V)
    V1 = list(G.nodes())
    exp = "Vertex Cover Marked with Red"
    tTaken = "Time Taken: " + str(t) + " seconds"
    for vertex in solution:
        V1.remove(vertex)
    nx.draw_networkx_nodes(G, pos, nodelist=V1, node_color="tab:blue")
    nx.draw_networkx_nodes(G, pos, nodelist=solution,  node_color="tab:red")
    nx.draw_networkx_edges(G, pos)
    nx.draw_networkx_labels(G, pos)
    plt.plot(X[0], min(Y)-0.2)
    plt.text(X[0], min(Y)-0.2, exp)
    plt.text(X[0], min(Y)-0.3, tTaken)
    plt.savefig("graph"+str(len(V))+"x"+str(len(E)))
    plt.close()

# - Function to get the edge set of the graph
def edge(aList):
    E = []
    for u in range(len(aList)):
        for v in aList[u+1]:
            if((v, u+1) not in E):
                E.append((u+1, v))
    return E


# - Function to check if the given subset of vertices is a valid vertex cover
def check(aList, E, c):
    Ecopy = copy.deepcopy(E)                #Ecopy is a copy of edge set E
    for i in range(len(c)):                 #c is a binary number where, c_i == 1 => vertex i+1 is in the subset V' 
        if(int(c[i]) == 1):                 #V' is the vertex cover we are trying to find.
            for j in aList[i+1]:
                if (i+1, j) in Ecopy:       #The logic behind check() is to remove those edges from Ecopy
                    Ecopy.remove((i+1, j))  #that are adjacent to vertex i+1 which we get from c, as stated above.
                elif (j, i+1) in Ecopy:
                    Ecopy.remove((j, i+1))
    if(len(Ecopy) == 0):                    #So, if Ecopy is empty after removing, that implies the vertex set V' covers all the edges.
        return True
    return False


# - Function to count number of 1 in c. i.e. the size of the current subset V'
def count(c):
    k = 0
    for i in c:
        if int(i) == 1:
            k+=1
    return k

# - Function which use bitmask to generate subsets of vertex set and checks if the subset is a vertex cover or not (using check() defined above)
def vertex_cover(aList):
  E = edge(aList)
  n = len(aList)
  minSize = n
  sol = "1"*minSize
  for i in range(int(math.pow(2, n))):          #Since there are 2^n number of subsets of the Vertex Set, i ranges from 0 to 2^n
    binaryOf_i = str(bin(i)+"")[2:]             #I use bitmask to represent the subset, which means 1 represents the vertex is in the subset and 0 represents it is not.
    c = "0"*(n - len(binaryOf_i)) + binaryOf_i  #In this line, I am adding 0 to the binary number to make the bitmask of size n.
    val = check(aList, E, c)                    #check() function gives True if the subset is a valid vertex cover, otherwise it returns False.
    if(val == True and count(c)<minSize):       #since we want the smallest vertex cover, we are checking if the size is less than the previous smallest vertex cover.
      minSize = count(c)                        #Note that minSize is initialized to n, as it is the size of the trivial Vertex Cover (the Vertex set itself)
      sol = c

  solFinal = []                                 #Finally we convert the bitmask into an array containing the vertices of the vertex cover.
  for i in range(len(sol)):
    if(int(sol[i]) == 1):
      solFinal.append(i+1)
  return solFinal


# - Function to Save the output file
def saveOutput(graphs, solutions, times):
    writer = csv.writer(fOut)
    writer.writerow(["n", "m", "Smallest VC", "Size of VC", "Time taken to compute (in seconds)"])
    for g in range(len(graphs)):
        E = edge(graphs[g])
        V = list(graphs[g].keys())
        writer.writerow([len(V), len(E), solutions[g], len(solutions[g]), times[g]])
        



#MAIN FUNCTION
solutions = []
times = []
for graph in graphs:
    t_in = time.time()
    solution = vertex_cover(graph)
    t_out = time.time()
    solutions.append(solution)
    times.append(t_out - t_in)
    displayGraph(graph, solution, t_out-t_in)

saveOutput(graphs, solutions, times)
print("\nGraphs saved as images, with name graph(n)x(m), where n is number of vertices, and m is number of edges.")

fOut.close()
print("\nOutput saved!")
