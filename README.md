# Protein-Ligand System Builder with OpenMM

This repository aims to **build and simulate protein-ligand complexes** using [OpenMM] and [openmmforcefields]

## Contents

The repository includes two main Python scripts:

- `build_system_protein_ligand.py`: Builds a simulation-ready system from a protein.pdb and ligand.sdf input.
- `run_system_openmm.py': Runs a molecular dynamics simulation using the system built with 'build_system_protein_ligand.py'.

## How to Use

Instructions for using each script are provided in their respective directories:

- [`build_system_protein_ligand/`](./build_system_protein_ligand): Step-by-step guide for system setup.
- [`run_system_openmm/`](./run_system_openmm): Instructions for running molecular dynamics simulations.

## Example Systems

The folder [`protein_ligand_examples/`](./protein_ligand_examples) contains example systems. Each example includes:

- **Protein structures** in `.pdb` format.
- **Ligands/cofactors** in `.sdf` format.

These examples can be used as test cases to verify the functionality of the system-building and simulation scripts.
