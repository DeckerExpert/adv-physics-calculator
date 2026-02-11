# Advanced Physics Calculator
An physics calculator made using Python and Qt6. There are 15 formulas available for use. 
1. Capacitance
2. Density
3. Electrical Power
4. Gravitational Force
5. Gravitational Potential Energy
6. Heat Energy (Specific Heat)
7. Ideal Gas Law
8. Kinetic Energy
9. Mass-Energy Equivalence
10. Momentum
11. Newton's 2nd Law
12. Ohm's Law
13. Thin Lens Equation
14. Wave Equation
    
\
In the code, you may have noticed multiple ```.py``` files. Here's the differences between them all. 
1. ```physics-calculator.py``` is the first version, only includes 8 formulas and is very basic. 
2. ```physics-calculator-v2``` is the second version, includes 14 formulas.
3. ```physics-calculator-v3``` is the third and final version, this includes a formula preview made with an HTML Webview.
4. ```kalkulator-fisika```, ```kalkulator-fisika-v2```, and ```kalkulator-fisika-v3``` are all the same as the first three's respective versions, except the GUI is in Indonesian.

Licensed in GPLv3

# Usage
Select the desired formula. \
There should be multiple entry fields; Fill in the known variables and either input "```?```" in the unknown variable or leave the unknown varaible as blank. \
Once inputed, click the big, blue ```Calculate Unknown (?)``` button to then calculate the unknown variable.

# Build & Prerequisites
!DISCLAIMER!
This was made and compiled in EndeavourOS (Arch Linux). Theoretically, it can be compiled and ran as well in a Windows environment, however this is untested. Refer to the Windows Python documentation to how to prepare and build this project. \
\
You need Python installed to build this. Refer to your distro's wiki for instructions to install Python. \
In the terminal, prepare the virtual environment :
```bash
python -m venv venv
source venv/bin/activate
```
Install the prerequisite packages using ```pip```
```bash
pip install pyside6 pyinstaller
```
In the directory containing the ```.py``` file, compile using : 
```bash
pyinstaller --noconsole --onefile --name="PhysicsCalculator" physics-calculator-v3.py
```
Note 1 : The ```--name=``` pass's value can be changed to what is desired to be the program's filename. \
Note 2 : The ```physics-caclulator-v3.py``` argument can be changed to then build] whatever version is desired, that being ```physics-calculator.py```, ```v2```, and the respective Indonesian equivalent. \
\
The compiled files can then be found in the ```/dist/``` directory. \
To run :
```bash
./PhysicsCalculator/
```

