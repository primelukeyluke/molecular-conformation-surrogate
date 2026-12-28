from rdkit import Chem
from rdkit.Chem import AllChem
mol = Chem.MolFromSmiles("CCCC")
butane = Chem.AddHs(mol)
print(butane.GetNumAtoms())
print(butane.GetNumConformers())
AllChem.EmbedMolecule(butane, randomSeed=42)
print(butane.GetNumConformers())
rules = AllChem.MMFFGetMoleculeProperties(butane)
gauche_energy = AllChem.MMFFGetMoleculeForceField(butane, rules).CalcEnergy()
print(gauche_energy)
from rdkit.Chem import rdMolTransforms
conformer = butane.GetConformer(0)
print(rdMolTransforms.GetDihedralDeg(conformer, 0, 1, 2,3))
rdMolTransforms.SetDihedralDeg(conformer, 0, 1, 2, 3, 180.0)
AllChem.MMFFOptimizeMolecule(butane)
anti_energy = AllChem.MMFFGetMoleculeForceField(butane, rules).CalcEnergy()
x_list = []
y_list = []
for num in range(0, 370, 10):
    rdMolTransforms.SetDihedralDeg(conformer, 0, 1, 2, 3, num)
    ff = AllChem.MMFFGetMoleculeForceField(butane, rules)
    ff.Initialize()
    ff.MMFFAddTorsionConstraint(0, 1, 2, 3, False, num, num, 1000.0)
    ff.Minimize(maxIts=1000)
    energy = AllChem.MMFFGetMoleculeForceField(butane, rules).CalcEnergy()
    relative_energy = energy - anti_energy  # Adjusting energy to make the minimum energy zero
    print(num, relative_energy)
    x_list.append(num)
    y_list.append(relative_energy)
import matplotlib.pyplot as plt
plt.plot(x_list, y_list)
plt.xlabel("Dihedral Angle (degrees)")
plt.ylabel("Relative Energy (kcal/mol)")
plt.title("Butane Dihedral Energy Profile")
plt.show()
import pandas as pd
data = pd.DataFrame({"Angle": x_list, "Energy": y_list})
data.to_csv("butane_data.csv", index=False)