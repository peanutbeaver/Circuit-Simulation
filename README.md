# Circuit-Simulation
Telecommuncation Networks Course Assignment. 
A program which simulates the allocation and deallocation of resources according to the topology, capacities and demands outlined in the given JSON file!

JSON file for testing: cs1.json

Parameters of the script: python3 client.py cs.json

Structure of the output:

 event number. < event name >: < node1 > <-> < node2 > st:< simulation time > [- < successful/unsuccessful >] 

Ex.:

1. demand allocation: A<->C st:1 – successful
2. demand allocation: B<->C st:2 – successful
3. demand deallocation: A<->C st:5
4. demand allocation: D<->C st:6 – successful
5. demand allocation: A<->C st:7 – unsuccessful
…
