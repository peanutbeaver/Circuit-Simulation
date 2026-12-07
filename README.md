# Circuit Simulation
Telecommuncation Networks Course Assignment.

A Python simulation of **circuit-switched networking**: connections between endpoints reserve bandwidth on every link along their path, and new connections are refused when there is not enough capacity left.

The network, its link capacities, the allowed paths and the connection requests are all read from a JSON file.

---

## How it works

The test network in `cs1.json` (every link has a capacity of 10):

```mermaid
flowchart LR
    A --- S1
    B --- S2
    D --- S4
    S1 --- S4
    S1 --- S3
    S2 --- S3
    S4 --- C
    S3 --- C
```

`A`, `B`, `C` and `D` are endpoints, and `S1` to `S4` are switches.

The simulation steps through time from `1` to `duration`. At each step:

1. **Deallocation:** demands whose end time has come release their bandwidth on every link of their circuit.
2. **Allocation:** for each new demand, the program tries the possible circuits between its two endpoints in order and takes the first one where **every link** still has enough free capacity.
   - If such a circuit is found, the bandwidth is reserved, and the result is `successful`.
   - If not, the demand is refused, and the result is `unsuccessful`.

Each event is printed as it happens.

---

## Requirements

- Python 3
- No external libraries (standard library only)

---

## Usage

```bash
python3 client.py <network.json>
```

Example:

```bash
python3 client.py cs1.json
```

Output:

```
1. demand allocation: A<->C st:1 - successful
2. demand allocation: B<->C st:2 - successful
3. demand deallocation: A<->C st:5
4. demand allocation: D<->C st:6 - successful
5. demand allocation: A<->C st:7 - unsuccessful
6. demand deallocation: B<->C st:10
7. demand deallocation: D<->C st:10
```

Event 5 fails because both of A's routes to C are full: `S1-S4-C` uses the `S4-C` link held by D, and `S1-S3-C` uses the `S3-C` link held by B.

### Output format

```
<event number>. <event name>: <node1><-><node2> st:<simulation time> [- successful/unsuccessful]
```

---

## Input format

| Key | Description |
|---|---|
| `end-points` | Endpoint names (e.g. `A`, `B`, `C`, `D`) |
| `switches` | Switch names (e.g. `S1` to `S4`) |
| `links` | Connections between two nodes, each with a `capacity` |
| `possible-circuits` | Allowed paths, as lists of nodes from source to destination |
| `simulation.duration` | Number of time steps to simulate |
| `simulation.demands` | Requests with `start-time`, `end-time`, `end-points` and `demand` (bandwidth) |

Example demand:

```json
{
  "start-time": 1,
  "end-time": 5,
  "end-points": ["A", "C"],
  "demand": 10.0
}
```

---

## Project structure

```
.
├── client.py   # The simulation
├── cs1.json    # Test network and demands
└── README.md
```

---

## About

Built as a course assignment for **Telecommunication Networks** at Eötvös Loránd University (ELTE), Budapest.
