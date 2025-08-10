#!/usr/bin/env python3

import time
import argparse
from sys import stdout
from openmm.app import (Simulation, PDBFile, StateDataReporter, PDBReporter, DCDReporter)
from openmm import LangevinIntegrator, CustomIntegrator, Platform, XmlSerializer
from openmm.unit import kelvin, picosecond, femtoseconds


def run_system(args):
    
    start_total = time.time()
    with open(args.system_xml, 'r') as f:
        system = XmlSerializer.deserialize(f.read())

    pdb = PDBFile(args.system_pdb)
    
    platform = Platform.getPlatformByName(args.platform)
    
    if args.platform == "CPU":
        try:
            print(f"{args.platform}: {platform.getPropertyDefaultValue('Threads')} threads")
        except:
            print("Thread information not available")

    ### SIMULATION SETUP ###

    # --- First Minimization (CustomIntegrator) ---
    start = time.time()
    integrator = CustomIntegrator(0.001)
    simulation = Simulation(pdb.topology, system, integrator, platform)
    simulation.context.setPositions(pdb.positions)
    simulation.minimizeEnergy(maxIterations=100)
    minimized_positions = simulation.context.getState(getPositions=True).getPositions()
    print(f"First minimization: {time.time() - start:.2f} s")
    
    ## Set temperature ##
    
    Tstart = args.tempStart
    Tend = args.tempEnd

    # --- Second Minimization (LangevinIntegrator) ---
    start = time.time()
    integrator = LangevinIntegrator(Tstart * kelvin, 1 / picosecond, args.timeStep * femtoseconds)
    simulation = Simulation(pdb.topology, system, integrator, platform)
    simulation.context.setPositions(minimized_positions)
    simulation.context.setVelocitiesToTemperature(Tstart * kelvin)
    simulation.minimizeEnergy(maxIterations=100)
    print(f"Second minimization: {time.time() - start:.2f} s")
    
    # --- save Topology and Position after minimize -----
    
    state = simulation.context.getState(getPositions=True)
    final_positions = state.getPositions()
    with open("minimized_system.pdb", "w") as f:
        PDBFile.writeFile(simulation.topology, final_positions, f)
    
    #### REPORTERS ####

    reporter_frequency = args.reportFrequency if args.reportFrequency > 0 else max(int(args.steps // 400), 1)
    simulation.reporters.append(StateDataReporter(stdout, reporter_frequency, step=True, potentialEnergy=True, temperature=True))
    simulation.reporters.append(StateDataReporter("output.log", reporter_frequency, step=True, potentialEnergy=True, temperature=True))
    simulation.reporters.append(PDBReporter("movie.pdb", reporter_frequency, enforcePeriodicBox=False))
    simulation.reporters.append(DCDReporter("movie.dcd", reporter_frequency, enforcePeriodicBox=False))

    #### START SIMULATION ####

    print("Starting simulation...")
    start_sim = time.time()

    if int(args.steps) < 500:
        snapShotCount = int(args.steps / reporter_frequency)
    else:
        snapShotCount = 500
    stepsPerT = int(args.steps / snapShotCount)

    if args.simulation_mode == 0:
        simulation.step(int(args.steps))
    elif args.simulation_mode == 1:
        deltaT = (Tend - Tstart) / snapShotCount
        for i in range(snapShotCount):
            integrator.setTemperature((Tstart + deltaT * i) * kelvin)
            simulation.step(stepsPerT)

    print(f"Simulation time: {time.time() - start_sim:.2f} s")
    print(f"Total runtime: {time.time() - start_total:.2f} s")

#### === MAIN ===

def main():
    parser = argparse.ArgumentParser(description="Run OpenMM simulation with annealing or constant temperature")
    parser.add_argument("system_pdb", help="Input PDB filename")
    parser.add_argument("system_xml", help="Input xml filename")
    parser.add_argument("-p", "--platform", type=str, default="OpenCL")
    parser.add_argument("-s", "--steps", type=float, default=2e4, help="Total number of simulation steps")
    parser.add_argument("--tempStart", type=float, default=300, help="Starting temperature")
    parser.add_argument("--tempEnd", type=float, default=200, help="Ending temperature")
    parser.add_argument("-m", "--simulation_mode", type=int, default=1, help="0: constant temperature, 1: annealing")
    parser.add_argument("-r", "--reportFrequency", type=int, default=-1, help="Reporting frequency")
    parser.add_argument("--timeStep", type=int, default=2, help="Integrator time step (fs)")
    args = parser.parse_args()
    run_system(args)

if __name__ == "__main__":
    main()
