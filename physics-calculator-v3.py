import sys
import math
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QComboBox, QFormLayout, QLineEdit, QPushButton,
                               QLabel, QMessageBox, QScrollArea)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class PhysicsCalculator(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Advanced SI Physics Solver (Qt6)")
        self.resize(550, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.layout = QVBoxLayout(central_widget)
        self.layout.setSpacing(15)

        title_font = QFont("Arial", 12, QFont.Bold)
        eq_font = QFont("Times New Roman", 16, QFont.Bold)

        self.lbl_select = QLabel("Select Formula:")
        self.lbl_select.setFont(title_font)
        self.layout.addWidget(self.lbl_select)

        self.combo_formulas = QComboBox()
        self.layout.addWidget(self.combo_formulas)

        self.lbl_eq = QLabel("")
        self.lbl_eq.setFont(eq_font)
        self.lbl_eq.setAlignment(Qt.AlignCenter)
        self.lbl_eq.setTextFormat(Qt.RichText)
        self.lbl_eq.setStyleSheet("""
            QLabel {
                background-color: #f0f0f0;
                border: 2px solid #cccccc;
                border-radius: 5px;
                padding: 15px;
                color: #333333;
            }
        """)
        self.layout.addWidget(self.lbl_eq)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.input_container = QWidget()
        self.form_layout = QFormLayout(self.input_container)
        self.form_layout.setSpacing(10)
        self.scroll.setWidget(self.input_container)
        self.layout.addWidget(self.scroll)

        self.btn_calc = QPushButton("Calculate Unknown (?)")
        self.btn_calc.setMinimumHeight(50)
        self.btn_calc.setStyleSheet("background-color: #0078d7; color: white; font-weight: bold; font-size: 14px;")
        self.layout.addWidget(self.btn_calc)

        self.lbl_result = QLabel("Result: ")
        self.lbl_result.setFont(title_font)
        self.lbl_result.setStyleSheet("color: #2ecc71; border: 1px solid gray; padding: 10px; background: #222;")
        self.lbl_result.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.layout.addWidget(self.lbl_result)

        self.formulas = self.get_formulas()
        self.combo_formulas.addItems(sorted(self.formulas.keys()))

        self.combo_formulas.currentTextChanged.connect(self.update_inputs)
        self.btn_calc.clicked.connect(self.solve)

        self.inputs = {}
        self.update_inputs(self.combo_formulas.currentText())

    def get_formulas(self):
        return {
            "Newton's 2nd Law (Force)": {
                "equation": "F = m · a",
                "vars": {"Force (F)": "N", "Mass (m)": "kg", "Acceleration (a)": "m/s²"},
                "solver": self.solve_newton_2nd
            },
            "Kinetic Energy": {
                "equation": "KE = &frac12; m v<sup>2</sup>",
                "vars": {"Energy (KE)": "J", "Mass (m)": "kg", "Velocity (v)": "m/s"},
                "solver": self.solve_ke
            },
            "Gravitational Potential Energy": {
                "equation": "PE = m · g · h",
                "vars": {"Energy (PE)": "J", "Mass (m)": "kg", "Gravity (g)": "m/s²", "Height (h)": "m"},
                "solver": self.solve_pe
            },
            "Momentum": {
                "equation": "p = m · v",
                "vars": {"Momentum (p)": "kg·m/s", "Mass (m)": "kg", "Velocity (v)": "m/s"},
                "solver": self.solve_momentum
            },
            "Density": {
                "equation": "&rho; = m / V",
                "vars": {"Density (ρ)": "kg/m³", "Mass (m)": "kg", "Volume (V)": "m³"},
                "solver": self.solve_density
            },
            "Ohm's Law": {
                "equation": "V = I · R",
                "vars": {"Voltage (V)": "V", "Current (I)": "A", "Resistance (R)": "Ω"},
                "solver": self.solve_ohm
            },
            "Electrical Power": {
                "equation": "P = V · I",
                "vars": {"Power (P)": "W", "Voltage (V)": "V", "Current (I)": "A"},
                "solver": self.solve_power
            },
            "Capacitance": {
                "equation": "Q = C · V",
                "vars": {"Charge (Q)": "C", "Capacitance (C)": "F", "Voltage (V)": "V"},
                "solver": self.solve_capacitance
            },
            "Gravitational Force": {
                "equation": "F = G · (m<sub>1</sub> m<sub>2</sub>) / r<sup>2</sup>",
                "vars": {"Force (F)": "N", "Mass 1 (m1)": "kg", "Mass 2 (m2)": "kg", "Distance (r)": "m"},
                "solver": self.solve_gravity
            },
            "Wave Equation": {
                "equation": "v = f · &lambda;",
                "vars": {"Velocity (v)": "m/s", "Frequency (f)": "Hz", "Wavelength (λ)": "m"},
                "solver": self.solve_wave
            },
            "Ideal Gas Law": {
                "equation": "P · V = n · R · T",
                "vars": {"Pressure (P)": "Pa", "Volume (V)": "m³", "Moles (n)": "mol", "Temperature (T)": "K"},
                "solver": self.solve_ideal_gas
            },
            "Heat Energy (Specific Heat)": {
                "equation": "Q = m · c · &Delta;T",
                "vars": {"Heat (Q)": "J", "Mass (m)": "kg", "Specific Heat (c)": "J/kg·K", "Change in Temp (ΔT)": "K"},
                "solver": self.solve_heat
            },
            "Mass-Energy Equivalence": {
                "equation": "E = m · c<sup>2</sup>",
                "vars": {"Energy (E)": "J", "Mass (m)": "kg"},
                "solver": self.solve_einstein
            },
            "Thin Lens Equation": {
                "equation": "1/f = 1/d<sub>o</sub> + 1/d<sub>i</sub>",
                "vars": {"Focal Length (f)": "m", "Object Dist (do)": "m", "Image Dist (di)": "m"},
                "solver": self.solve_lens
            },
            "Kinetic Friction": {
                "equation": "f = &mu; · N",
                "vars": {"Friction Force (f)": "N", "Coefficient (μ)": "unitless", "Normal Force (N)": "N"},
                "solver": self.solve_friction
            }
        }

    def update_inputs(self, formula_name):
        eq_html = self.formulas[formula_name]["equation"]
        self.lbl_eq.setText(eq_html)

        while self.form_layout.rowCount() > 0:
            self.form_layout.removeRow(0)

        self.inputs = {}
        vars_dict = self.formulas[formula_name]["vars"]

        for label, unit in vars_dict.items():
            line_edit = QLineEdit()
            line_edit.setPlaceholderText(f"Value or ? [{unit}]")
            self.inputs[label] = line_edit
            self.form_layout.addRow(f"{label} [{unit}]:", line_edit)

        self.lbl_result.setText("Result: ")

    def get_values(self):
        values = {}
        unknown_key = None
        for key, widget in self.inputs.items():
            text = widget.text().strip()
            if text == "?" or text == "":
                if unknown_key is not None:
                    raise ValueError("Only one variable can be unknown (?)")
                unknown_key = key
                values[key] = None
            else:
                try:
                    values[key] = float(text)
                except ValueError:
                    raise ValueError(f"Invalid number for {key}")
        if unknown_key is None:
            raise ValueError("Please put a '?' in one field to solve for it.")
        return values, unknown_key

    def solve(self):
        formula_name = self.combo_formulas.currentText()
        solver_func = self.formulas[formula_name]["solver"]
        try:
            vals, unknown = self.get_values()
            result = solver_func(vals, unknown)
            unit = self.formulas[formula_name]["vars"][unknown]
            self.lbl_result.setText(f"Result: {unknown} = {result:.4g} {unit}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # logic
    def solve_newton_2nd(self, v, u):
        if u == "Force (F)": return v["Mass (m)"] * v["Acceleration (a)"]
        if u == "Mass (m)": return v["Force (F)"] / v["Acceleration (a)"]
        if u == "Acceleration (a)": return v["Force (F)"] / v["Mass (m)"]

    def solve_ke(self, v, u):
        if u == "Energy (KE)": return 0.5 * v["Mass (m)"] * (v["Velocity (v)"]**2)
        if u == "Mass (m)": return (2 * v["Energy (KE)"]) / (v["Velocity (v)"]**2)
        if u == "Velocity (v)": return math.sqrt((2 * v["Energy (KE)"]) / v["Mass (m)"])

    def solve_pe(self, v, u):
        if u == "Energy (PE)": return v["Mass (m)"] * v["Gravity (g)"] * v["Height (h)"]
        if u == "Mass (m)": return v["Energy (PE)"] / (v["Gravity (g)"] * v["Height (h)"])
        if u == "Height (h)": return v["Energy (PE)"] / (v["Mass (m)"] * v["Gravity (g)"])
        if u == "Gravity (g)": return v["Energy (PE)"] / (v["Mass (m)"] * v["Height (h)"])

    def solve_momentum(self, v, u):
        if u == "Momentum (p)": return v["Mass (m)"] * v["Velocity (v)"]
        if u == "Mass (m)": return v["Momentum (p)"] / v["Velocity (v)"]
        if u == "Velocity (v)": return v["Momentum (p)"] / v["Mass (m)"]

    def solve_density(self, v, u):
        if u == "Density (ρ)": return v["Mass (m)"] / v["Volume (V)"]
        if u == "Mass (m)": return v["Density (ρ)"] * v["Volume (V)"]
        if u == "Volume (V)": return v["Mass (m)"] / v["Density (ρ)"]

    def solve_ohm(self, v, u):
        if u == "Voltage (V)": return v["Current (I)"] * v["Resistance (R)"]
        if u == "Current (I)": return v["Voltage (V)"] / v["Resistance (R)"]
        if u == "Resistance (R)": return v["Voltage (V)"] / v["Current (I)"]

    def solve_power(self, v, u):
        if u == "Power (P)": return v["Voltage (V)"] * v["Current (I)"]
        if u == "Voltage (V)": return v["Power (P)"] / v["Current (I)"]
        if u == "Current (I)": return v["Power (P)"] / v["Voltage (V)"]

    def solve_capacitance(self, v, u):
        if u == "Charge (Q)": return v["Capacitance (C)"] * v["Voltage (V)"]
        if u == "Capacitance (C)": return v["Charge (Q)"] / v["Voltage (V)"]
        if u == "Voltage (V)": return v["Charge (Q)"] / v["Capacitance (C)"]

    def solve_gravity(self, v, u):
        G = 6.67430e-11
        if u == "Force (F)": return (G * v["Mass 1 (m1)"] * v["Mass 2 (m2)"]) / (v["Distance (r)"]**2)
        if u == "Distance (r)": return math.sqrt((G * v["Mass 1 (m1)"] * v["Mass 2 (m2)"]) / v["Force (F)"])
        if u == "Mass 1 (m1)": return (v["Force (F)"] * (v["Distance (r)"]**2)) / (G * v["Mass 2 (m2)"])
        if u == "Mass 2 (m2)": return (v["Force (F)"] * (v["Distance (r)"]**2)) / (G * v["Mass 1 (m1)"])

    def solve_wave(self, v, u):
        if u == "Velocity (v)": return v["Frequency (f)"] * v["Wavelength (λ)"]
        if u == "Frequency (f)": return v["Velocity (v)"] / v["Wavelength (λ)"]
        if u == "Wavelength (λ)": return v["Velocity (v)"] / v["Frequency (f)"]

    def solve_ideal_gas(self, v, u):
        R = 8.314
        if u == "Pressure (P)": return (v["Moles (n)"] * R * v["Temperature (T)"]) / v["Volume (V)"]
        if u == "Volume (V)": return (v["Moles (n)"] * R * v["Temperature (T)"]) / v["Pressure (P)"]
        if u == "Moles (n)": return (v["Pressure (P)"] * v["Volume (V)"]) / (R * v["Temperature (T)"])
        if u == "Temperature (T)": return (v["Pressure (P)"] * v["Volume (V)"]) / (v["Moles (n)"] * R)

    def solve_heat(self, v, u):
        if u == "Heat (Q)": return v["Mass (m)"] * v["Specific Heat (c)"] * v["Change in Temp (ΔT)"]
        if u == "Mass (m)": return v["Heat (Q)"] / (v["Specific Heat (c)"] * v["Change in Temp (ΔT)"])
        if u == "Specific Heat (c)": return v["Heat (Q)"] / (v["Mass (m)"] * v["Change in Temp (ΔT)"])
        if u == "Change in Temp (ΔT)": return v["Heat (Q)"] / (v["Mass (m)"] * v["Specific Heat (c)"])

    def solve_einstein(self, v, u):
        c = 299792458
        if u == "Energy (E)": return v["Mass (m)"] * (c**2)
        if u == "Mass (m)": return v["Energy (E)"] / (c**2)

    def solve_lens(self, v, u):
        if u == "Focal Length (f)": return 1 / ((1/v["Object Dist (do)"]) + (1/v["Image Dist (di)"]))
        if u == "Object Dist (do)": return 1 / ((1/v["Focal Length (f)"]) - (1/v["Image Dist (di)"]))
        if u == "Image Dist (di)": return 1 / ((1/v["Focal Length (f)"]) - (1/v["Object Dist (do)"]))

    def solve_friction(self, v, u):
        if u == "Friction Force (f)": return v["Coefficient (μ)"] * v["Normal Force (N)"]
        if u == "Normal Force (N)": return v["Friction Force (f)"] / v["Coefficient (μ)"]
        if u == "Coefficient (μ)": return v["Friction Force (f)"] / v["Normal Force (N)"]

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = PhysicsCalculator()
    window.show()
    sys.exit(app.exec())
