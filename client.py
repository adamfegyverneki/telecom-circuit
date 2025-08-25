import sys
import json

def load_json(json_file):
    with open(json_file, 'r') as file:
        data = json.load(file)
    return data

if len(sys.argv) < 2:
    print("Not enough arguments")
    sys.exit(1)

json_file = sys.argv[1]
circuit_board = load_json(json_file)

possible_circuits = circuit_board["possible-circuits"]
demands = circuit_board["simulation"]["demands"]
occupied_routes = []
reserved_switches = []
step_count = 0
sim_time = 0

def reserve_switches(demand):
    global step_count
    success = False
    for circuit in possible_circuits:
        if circuit[0] == demand["end-points"][0] and circuit[-1] == demand["end-points"][-1]:
            switches_to_reserve = [switch for switch in circuit[1:-1] if switch not in reserved_switches]
            if len(switches_to_reserve) == len(circuit[1:-1]):
                reserved_switches.extend(switches_to_reserve)
                occupied_routes.append(circuit)
                success = True
                break
    step_count += 1
    print(str(step_count) + ". igény foglalás: " + demand["end-points"][0] + "<->" + demand["end-points"][-1] + " st:" + str(sim_time) + " – sikeres" if success else str(step_count) + ". igény foglalás: " + demand["end-points"][0] + "<->" + demand["end-points"][-1] + " st:" + str(sim_time) + " – sikertelen")

def free_switches(demand):
    global step_count
    is_established = False
    for route in occupied_routes:
        if route[0] == demand["end-points"][0] and route[-1] == demand["end-points"][-1]:
            reserved_switches[:] = [switch for switch in reserved_switches if switch not in route[1:-1]]
            is_established = True
            occupied_routes.remove(route)
            break
        else:
            is_established = False
    step_count += 1
    if is_established: print(str(step_count) + ". igény felszabadítás: " + demand["end-points"][0] + "<->" + demand["end-points"][-1] + " st:" + str(sim_time))

def simulation_init(simulation):
    global sim_time
    for sim_time in range(simulation["duration"]):
        for j in range(len(demands)):
            if(demands[j]["start-time"] == sim_time):
                reserve_switches(demands[j])
            if(demands[j]["end-time"] == sim_time):
                free_switches(demands[j])

simulation_init(circuit_board["simulation"])