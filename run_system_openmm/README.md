
# OpenMM Simulation Runner

This repository contains a script to run an OpenMM simulation using a PDB file for topology and an XML file for the system configuration.

## Input

Before running the simulation, you need to generate a system where all atoms are properly defined and compatible with the OpenMM format.

This folder includes an example setup:
- `system.pdb` – PDB file defining the topology
- `system.xml` – XML file with the system configuration (e.g., forces, constraints, parameters)

## Usage

To run the simulation example, use the following command:

```bash
python run_system.py system.pdb system.xml -p CPU -s 5000 --tempStart 400 --tempEnd 400 -m 0 -r 50 --timeStep 1
```

### Positional Arguments

| Argument      | Description              |
|---------------|--------------------------|
| `system_pdb`  | Input PDB filename       |
| `system_xml`  | Input XML filename       |

### Optional Arguments

| Option                                    | Description                                                                 |
|-------------------------------------------|-----------------------------------------------------------------------------|
| `-h, --help`                              | Show help message and exit                                                  |
| `-p PLATFORM, --platform`                 | Platform to use (e.g., CPU, CUDA, OpenCL)                                   |
| `-s STEPS, --steps`                       | Total number of simulation steps                                            |
| `--tempStart TEMPSTART`                   | Starting temperature (K)                                                    |
| `--tempEnd TEMPEND`                       | Ending temperature (K)                                                      |
| `-m SIMULATION_MODE, --simulation_mode`   | Simulation mode: `0` = constant temperature, `1` = annealing                |
| `-r REPORTFREQUENCY, --reportFrequency`   | Frequency of reporting steps to log and trajectory files                    |
| `--timeStep TIMESTEP`                     | Time step for the integrator (in femtoseconds)                              |

## Output Files

After the simulation, the following files will be generated:

- `output.log` – Log file with simulation progress
- `movie.dcd` – DCD trajectory file
- `movie.pdb` – Final structure in PDB format
- `minimized_system.pdb` – Energy-minimized structure, aligned with the trajectory in `movie.dcd`
