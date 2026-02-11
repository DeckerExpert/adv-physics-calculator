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

        self.setWindowTitle("Kalkulator Fisika SI Lengkap (Qt6)")
        self.resize(550, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.layout = QVBoxLayout(central_widget)
        self.layout.setSpacing(15)

        title_font = QFont("Arial", 12, QFont.Bold)
        eq_font = QFont("Times New Roman", 16, QFont.Bold)

        self.lbl_select = QLabel("Pilih Rumus:")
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

        self.btn_calc = QPushButton("Hitung Variabel (?)")
        self.btn_calc.setMinimumHeight(50)
        self.btn_calc.setStyleSheet("background-color: #0078d7; color: white; font-weight: bold; font-size: 14px;")
        self.layout.addWidget(self.btn_calc)

        self.lbl_result = QLabel("Hasil: ")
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
            "Hukum Newton II (Gaya)": {
                "equation": "F = m · a",
                "vars": {"Gaya (F)": "N", "Massa (m)": "kg", "Percepatan (a)": "m/s²"},
                "solver": self.solve_newton_2nd
            },
            "Energi Kinetik": {
                "equation": "EK = &frac12; m v<sup>2</sup>",
                "vars": {"Energi Kinetik (EK)": "J", "Massa (m)": "kg", "Kecepatan (v)": "m/s"},
                "solver": self.solve_ke
            },
            "Energi Potensial Gravitasi": {
                "equation": "EP = m · g · h",
                "vars": {"Energi (EP)": "J", "Massa (m)": "kg", "Gravitasi (g)": "m/s²", "Ketinggian (h)": "m"},
                "solver": self.solve_pe
            },
            "Momentum": {
                "equation": "p = m · v",
                "vars": {"Momentum (p)": "kg·m/s", "Massa (m)": "kg", "Kecepatan (v)": "m/s"},
                "solver": self.solve_momentum
            },
            "Massa Jenis (Densitas)": {
                "equation": "&rho; = m / V",
                "vars": {"Massa Jenis (ρ)": "kg/m³", "Massa (m)": "kg", "Volume (V)": "m³"},
                "solver": self.solve_density
            },
            "Hukum Ohm": {
                "equation": "V = I · R",
                "vars": {"Tegangan (V)": "V", "Kuat Arus (I)": "A", "Hambatan (R)": "Ω"},
                "solver": self.solve_ohm
            },
            "Daya Listrik": {
                "equation": "P = V · I",
                "vars": {"Daya (P)": "W", "Tegangan (V)": "V", "Kuat Arus (I)": "A"},
                "solver": self.solve_power
            },
            "Kapasitor": {
                "equation": "Q = C · V",
                "vars": {"Muatan (Q)": "C", "Kapasitansi (C)": "F", "Tegangan (V)": "V"},
                "solver": self.solve_capacitance
            },
            "Gaya Gravitasi Universal": {
                "equation": "F = G · (m<sub>1</sub> m<sub>2</sub>) / r<sup>2</sup>",
                "vars": {"Gaya (F)": "N", "Massa 1 (m1)": "kg", "Massa 2 (m2)": "kg", "Jarak (r)": "m"},
                "solver": self.solve_gravity
            },
            "Persamaan Gelombang": {
                "equation": "v = f · &lambda;",
                "vars": {"Cepat Rambat (v)": "m/s", "Frekuensi (f)": "Hz", "Panjang Gel (λ)": "m"},
                "solver": self.solve_wave
            },
            "Hukum Gas Ideal": {
                "equation": "P · V = n · R · T",
                "vars": {"Tekanan (P)": "Pa", "Volume (V)": "m³", "Mol (n)": "mol", "Suhu (T)": "K"},
                "solver": self.solve_ideal_gas
            },
            "Kalor (Panas)": {
                "equation": "Q = m · c · &Delta;T",
                "vars": {"Kalor (Q)": "J", "Massa (m)": "kg", "Kalor Jenis (c)": "J/kg·K", "Perubahan Suhu (ΔT)": "K"},
                "solver": self.solve_heat
            },
            "Kesetaraan Massa-Energi": {
                "equation": "E = m · c<sup>2</sup>",
                "vars": {"Energi (E)": "J", "Massa (m)": "kg"},
                "solver": self.solve_einstein
            },
            "Lensa Tipis": {
                "equation": "1/f = 1/s + 1/s'",
                "vars": {"Fokus (f)": "m", "Jarak Benda (s)": "m", "Jarak Bayangan (s')": "m"},
                "solver": self.solve_lens
            },
            "Gaya Gesek Kinetis": {
                "equation": "f = &mu; · N",
                "vars": {"Gaya Gesek (f)": "N", "Koefisien (μ)": "tanpa satuan", "Gaya Normal (N)": "N"},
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
            line_edit.setPlaceholderText(f"Isi nilai atau ? [{unit}]")
            self.inputs[label] = line_edit
            self.form_layout.addRow(f"{label} [{unit}]:", line_edit)

        self.lbl_result.setText("Hasil: ")

    def get_values(self):
        values = {}
        unknown_key = None
        for key, widget in self.inputs.items():
            text = widget.text().strip()
            if text == "?" or text == "":
                if unknown_key is not None:
                    raise ValueError("Hanya satu variabel yang boleh bertanda '?'")
                unknown_key = key
                values[key] = None
            else:
                try:
                    values[key] = float(text)
                except ValueError:
                    raise ValueError(f"Angka tidak valid untuk {key}")
        if unknown_key is None:
            raise ValueError("Mohon isi salah satu kolom dengan tanda '?' untuk menghitungnya.")
        return values, unknown_key

    def solve(self):
        formula_name = self.combo_formulas.currentText()
        solver_func = self.formulas[formula_name]["solver"]
        try:
            vals, unknown = self.get_values()
            result = solver_func(vals, unknown)
            unit = self.formulas[formula_name]["vars"][unknown]
            self.lbl_result.setText(f"Hasil: {unknown} = {result:.4g} {unit}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # logic

    def solve_newton_2nd(self, v, u):
        if u == "Gaya (F)": return v["Massa (m)"] * v["Percepatan (a)"]
        if u == "Massa (m)": return v["Gaya (F)"] / v["Percepatan (a)"]
        if u == "Percepatan (a)": return v["Gaya (F)"] / v["Massa (m)"]

    def solve_ke(self, v, u):
        if u == "Energi Kinetik (EK)": return 0.5 * v["Massa (m)"] * (v["Kecepatan (v)"]**2)
        if u == "Massa (m)": return (2 * v["Energi Kinetik (EK)"]) / (v["Kecepatan (v)"]**2)
        if u == "Kecepatan (v)": return math.sqrt((2 * v["Energi Kinetik (EK)"]) / v["Massa (m)"])

    def solve_pe(self, v, u):
        if u == "Energi (EP)": return v["Massa (m)"] * v["Gravitasi (g)"] * v["Ketinggian (h)"]
        if u == "Massa (m)": return v["Energi (EP)"] / (v["Gravitasi (g)"] * v["Ketinggian (h)"])
        if u == "Ketinggian (h)": return v["Energi (EP)"] / (v["Massa (m)"] * v["Gravitasi (g)"])
        if u == "Gravitasi (g)": return v["Energi (EP)"] / (v["Massa (m)"] * v["Ketinggian (h)"])

    def solve_momentum(self, v, u):
        if u == "Momentum (p)": return v["Massa (m)"] * v["Kecepatan (v)"]
        if u == "Massa (m)": return v["Momentum (p)"] / v["Kecepatan (v)"]
        if u == "Kecepatan (v)": return v["Momentum (p)"] / v["Massa (m)"]

    def solve_density(self, v, u):
        if u == "Massa Jenis (ρ)": return v["Massa (m)"] / v["Volume (V)"]
        if u == "Massa (m)": return v["Massa Jenis (ρ)"] * v["Volume (V)"]
        if u == "Volume (V)": return v["Massa (m)"] / v["Massa Jenis (ρ)"]

    def solve_ohm(self, v, u):
        if u == "Tegangan (V)": return v["Kuat Arus (I)"] * v["Hambatan (R)"]
        if u == "Kuat Arus (I)": return v["Tegangan (V)"] / v["Hambatan (R)"]
        if u == "Hambatan (R)": return v["Tegangan (V)"] / v["Kuat Arus (I)"]

    def solve_power(self, v, u):
        if u == "Daya (P)": return v["Tegangan (V)"] * v["Kuat Arus (I)"]
        if u == "Tegangan (V)": return v["Daya (P)"] / v["Kuat Arus (I)"]
        if u == "Kuat Arus (I)": return v["Daya (P)"] / v["Tegangan (V)"]

    def solve_capacitance(self, v, u):
        if u == "Muatan (Q)": return v["Kapasitansi (C)"] * v["Tegangan (V)"]
        if u == "Kapasitansi (C)": return v["Muatan (Q)"] / v["Tegangan (V)"]
        if u == "Tegangan (V)": return v["Muatan (Q)"] / v["Kapasitansi (C)"]

    def solve_gravity(self, v, u):
        G = 6.67430e-11
        if u == "Gaya (F)": return (G * v["Massa 1 (m1)"] * v["Massa 2 (m2)"]) / (v["Jarak (r)"]**2)
        if u == "Jarak (r)": return math.sqrt((G * v["Massa 1 (m1)"] * v["Massa 2 (m2)"]) / v["Gaya (F)"])
        if u == "Massa 1 (m1)": return (v["Gaya (F)"] * (v["Jarak (r)"]**2)) / (G * v["Massa 2 (m2)"])
        if u == "Massa 2 (m2)": return (v["Gaya (F)"] * (v["Jarak (r)"]**2)) / (G * v["Massa 1 (m1)"])

    def solve_wave(self, v, u):
        if u == "Cepat Rambat (v)": return v["Frekuensi (f)"] * v["Panjang Gel (λ)"]
        if u == "Frekuensi (f)": return v["Cepat Rambat (v)"] / v["Panjang Gel (λ)"]
        if u == "Panjang Gel (λ)": return v["Cepat Rambat (v)"] / v["Frekuensi (f)"]

    def solve_ideal_gas(self, v, u):
        R = 8.314
        if u == "Tekanan (P)": return (v["Mol (n)"] * R * v["Suhu (T)"]) / v["Volume (V)"]
        if u == "Volume (V)": return (v["Mol (n)"] * R * v["Suhu (T)"]) / v["Tekanan (P)"]
        if u == "Mol (n)": return (v["Tekanan (P)"] * v["Volume (V)"]) / (R * v["Suhu (T)"])
        if u == "Suhu (T)": return (v["Tekanan (P)"] * v["Volume (V)"]) / (v["Mol (n)"] * R)

    def solve_heat(self, v, u):
        if u == "Kalor (Q)": return v["Massa (m)"] * v["Kalor Jenis (c)"] * v["Perubahan Suhu (ΔT)"]
        if u == "Massa (m)": return v["Kalor (Q)"] / (v["Kalor Jenis (c)"] * v["Perubahan Suhu (ΔT)"])
        if u == "Kalor Jenis (c)": return v["Kalor (Q)"] / (v["Massa (m)"] * v["Perubahan Suhu (ΔT)"])
        if u == "Perubahan Suhu (ΔT)": return v["Kalor (Q)"] / (v["Massa (m)"] * v["Kalor Jenis (c)"])

    def solve_einstein(self, v, u):
        c = 299792458
        if u == "Energi (E)": return v["Massa (m)"] * (c**2)
        if u == "Massa (m)": return v["Energi (E)"] / (c**2)

    def solve_lens(self, v, u):
        if u == "Fokus (f)": return 1 / ((1/v["Jarak Benda (s)"]) + (1/v["Jarak Bayangan (s')"]))
        if u == "Jarak Benda (s)": return 1 / ((1/v["Fokus (f)"]) - (1/v["Jarak Bayangan (s')"]))
        if u == "Jarak Bayangan (s')": return 1 / ((1/v["Fokus (f)"]) - (1/v["Jarak Benda (s)"]))

    def solve_friction(self, v, u):
        if u == "Gaya Gesek (f)": return v["Koefisien (μ)"] * v["Gaya Normal (N)"]
        if u == "Gaya Normal (N)": return v["Gaya Gesek (f)"] / v["Koefisien (μ)"]
        if u == "Koefisien (μ)": return v["Gaya Gesek (f)"] / v["Gaya Normal (N)"]

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = PhysicsCalculator()
    window.show()
    sys.exit(app.exec())
