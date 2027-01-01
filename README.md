# Butane Conformational Energy Model

I created a surrogate model to approximate the relative energy of different butane conformations, which are the different ways you can change a molecule’s shape by rotating around its single bonds. A surrogate model is essentially any sort of algorithm that can approximate a complex calculation or simulation. These models are usually built because the complex version, though more accurate, is often very slow, and the surrogate provides a fast, inexpensive approximation. For example, a surrogate model can look like a line of best fit for a set of data points, with the most accurate approximations within the range of the data it was built from. Butane’s potential relative energy for its conformations is based on its twist angle, which is the rotational distance of one carbon end of butane (a 4-carbon chain molecule) relative to the other carbon end all around the middle 2 carbons. This is important because all the energies are dependent on inputs that fall only between 0 and 360 degrees, with outputs that repeat. When plotted, the graph seems to resemble a repeating wave. This information led me to believe that using a Fourier series as a template for the surrogate model would be most accurate.  

## Results
| Conformation | Energy above anti (kcal/mol) |
|---|---|
| Anti (180°) | 0 |
| Gauche (~65°) | 0.83 |
| Eclipsed, CH3/H (120°) | 3.96 |
| Eclipsed, CH3/CH3 (0°) | 5.2 |

Fitted model: `energy = 2.42 + 0.68*cos(x) + 1.94*cos(3x)`

Average error on the 8 hidden points: **0.18 kcal/mol**

![Model vs. calculated energies](butane-modeling/butane_energy_modeling_performance.png)

## Limitations

This model only covers butane. Its energies are compared to MMFF force field calculations, not experimental data.