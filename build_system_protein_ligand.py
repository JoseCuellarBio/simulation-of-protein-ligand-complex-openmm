#!/usr/bin/env python3

import argparse
from openmm.app import Simulation, ForceField, PDBFile, Modeller, PME, HBonds
from openmm import XmlSerializer
from openmm.unit import nanometer, molar
from openff.toolkit import Molecule
from openff.toolkit.topology import Topology as offTopology
from openff.units.openmm import to_openmm as offquantity_to_openmm
from openmmforcefields.generators import SMIRNOFFTemplateGenerator


def build_system_openmm(args):
    ### Define the Forcefields ###
    forcefield = ForceField(args.forcefield_protein, args.forcefield_water)

    ### Load protein ###
    protein = PDBFile(args.protein)
    modeller = Modeller(protein.topology, protein.positions)

    ### Load cofactors ###
    cofactors = Molecule.from_file(args.cofactors, file_format="sdf")
    if not isinstance(cofactors, list):
        cofactors = [cofactors]

    smirnoff = SMIRNOFFTemplateGenerator(
        molecules= cofactors,
        forcefield= args.forcefield_smirnoff
    )
    forcefield.registerTemplateGenerator(smirnoff.generator)

    for cofactor in cofactors:
        off_topology = offTopology.from_molecules([cofactor])
        omm_topology = off_topology.to_openmm()
        positions_cofactor = offquantity_to_openmm(cofactor.conformers[0])
        modeller.add(omm_topology, positions_cofactor)

    ### Add Solvent ###
    modeller.addSolvent(
        forcefield,
        model='tip3p',
        padding=1.0 * nanometer,
        neutralize=True,
        ionicStrength=0.1 * molar
    )

    ### Create System ###
    system = forcefield.createSystem(
        modeller.topology,
        nonbondedMethod=PME,
        nonbondedCutoff=1.0 * nanometer,
        constraints=HBonds
    )

    ### Save output ###
    with open('system.xml', 'w') as f:
        f.write(XmlSerializer.serialize(system))
    with open("system.pdb", "w") as f:
        PDBFile.writeFile(modeller.topology, modeller.positions, f)

def main():
    parser = argparse.ArgumentParser(description="Build OpenMM system with pdb and sdf file")
    parser.add_argument("protein", help="Input PDB filename")
    parser.add_argument("cofactors", help="Input sdf filename")
    parser.add_argument("--forcefield_protein", type=str, default="amber19-all.xml")
    parser.add_argument("--forcefield_water", type=str, default="amber19/tip3p.xml")
    parser.add_argument("--forcefield_smirnoff", type=str, default="openff-2.2.1.offxml")
    args = parser.parse_args()
    build_system_openmm(args)

if __name__ == "__main__":
    main()
    

