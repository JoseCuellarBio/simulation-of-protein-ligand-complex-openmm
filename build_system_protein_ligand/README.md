# build_system_protein_ligand.py

This script builds a complete molecular simulation system using **OpenMM**, starting from a protein in `.pdb` format 
and one or more ligands/cofactors in `.sdf` format. It uses force fields provided by OpenMM and OpenFF.

## Features

- Loads a protein structure (PDB)
- Loads ligands/cofactors (SDF)
- Applies force fields (Amber for protein/water, SMIRNOFF for ligands)
- Adds solvent with ions (TIP3P water model)
- Outputs:
  - `system.xml`: Serialized OpenMM system
  - `system.pdb`: Combined coordinates and topology

## Usage

```bash
python build_system_protein_ligand.py protein.pdb ligands.sdf
```

Optional arguments:

- `--forcefield_protein`: Protein force field (default: `amber19-all.xml`)
- `--forcefield_water`: Water force field (default: `amber19/tip3p.xml`)
- `--forcefield_smirnoff`: Ligand/cofactor force field (default: `openff-2.2.1.offxml`)

These default force fields are fully compatible and bundled with the OpenMM framework. You can override them by specifying a custom .xml or .offxml file, as long as it is supported by OpenMM (for proteins and water) or the OpenFF toolkit (for ligands and cofactors).

This script is designed to work with Amber force fields and SMIRNOFF (OpenFF) for small molecules. It is not compatible with CHARMM force fields, and may fail if you use GAFF-based parameters.

To explore available versions of Amber force fields, you can check the following directory:
<your_conda_path>/envs/openmmforcefields/lib/python3.13/site-packages/openmm/app/data

For available SMIRNOFF force fields (OpenFF), look in:
<your_conda_path>/envs/openmmforcefields/lib/python3.13/site-packages/openforcefields/offxml

## Requirements

- openmm
- openmmforcefields

