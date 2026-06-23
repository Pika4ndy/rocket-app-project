""" 
Student name: Andrianarivo Andy

Project Description:
Running this program will open a window created with tkinter with 3 pages:
- Calculation: To make the calculation needed for the rocket launch
- Simulation(unfinished): To make a rocket launch simulation and see how far you can go
- Analysis(unfinished): linked with simulation, supposed to display graphics and info about the rocket in the simulation

TODO:
- Calculation page
    - 

- Simulation page

- Analysis page

- Styling

- Enhacement:
    - 
"""
from math import sin, cos, pi, degrees, radians, log, exp
from astropy import constants as const # importing Physics constants

import matplotlib as mpl
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np

import tkinter as tk
from tkinter.ttk import Scale, Frame, Button, Label, Style, Entry, Label, Radiobutton

g0 = 9.80665

X_INDEX = 0
Y_INDEX = 1

#---------------- Tkinter Classes ------------------
# Because writing brut tkinter would be difficult to read I put them in classes more manageable

class RocketApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__(screenName= "🚀 Rocket Application 🚀", )

        self.title("🚀 Rocket Application 🚀")
        self.geometry("900x600")
        self.minsize(750, 550)

        self.style = Style()
        # print(self.style.theme_names())
        self.style.theme_use("clam")

        self.BG_DARK = "#121824"
        self.BG_LIGHT = "#1e2530"
        self.ACCENT_BLUE = "#00bcd4" 
        self.TEXT_COLOR = "#ffffff"

        # self.style.configure("TButton", background= self.BG_DARK, foreground= self.TEXT_COLOR)
        self.style.configure("Title.TLabel", font=("Georgia", 25), background= self.BG_LIGHT, foreground=self.TEXT_COLOR)
        self.style.configure("Subtitle.TLabel", font=("Georgia", 15))
        self.style.configure("Logo.TLabel", font=("Arial", 20))
        self.style.configure("TLabel", font=('Merriweather'))
        self.style.configure("Calculation.TFrame")


        self.container = Frame(self, border=2)
        self.container.pack(side= tk.RIGHT, fill=tk.BOTH, expand=True)

        self.sidebar = Frame(self, relief="solid")
        self.sidebar.pack(side=tk.LEFT, fill="y")

        self.pages = {}
        self.nav_buttons = {}

        for PageClass in (CalculationPage, SimulationPage, AnalysisPage):
            frame = PageClass(self.container, controller= self)

            self.pages[PageClass] = frame

            frame.grid(column=0, row=0, sticky="nsew")

        self.build_sidebar()

        self.show_page(CalculationPage)

    def show_page(self, page_class):
        self.pages[page_class].tkraise()

    def build_sidebar(self):
        title_logo = Label(
            self.sidebar, 
            text="Rocket Calculator", 
            foreground=self.TEXT_COLOR, 
            background=self.BG_DARK,
            padding= 30,
            style="Logo.TLabel"
            )

        title_logo.pack(fill=tk.X, side=tk.TOP)

        nav_items = [
            ("Calculation Page", CalculationPage),
            ("Simulation Page", SimulationPage),
            ("Analysis Page", AnalysisPage),
        ]

        for text, target_page in nav_items:
            btn = Button(
                self.sidebar,
                text=text,
                padding=12,
                command=lambda p=target_page: self.show_page(p),
                style="TButton"
            )

            btn.pack(fill=tk.X, pady=0)

            self.nav_buttons[target_page] = btn


class CalculationPage(Frame):
    def __init__(self, parent, controller: tk.Tk) -> None:
        super().__init__(parent, padding=10)
        self.parent = parent

        self.frames = {}

        def digit_validation(input_text: str):
            if input_text == "":
                return True
            return input_text.isdigit()
        
        def display_info():
            ...
        
        def write_delta_v_answer():
            argument_list = [self.Isp_ent, self.dry_mass_ent, self.fuel_mass_ent]

            dry_mass = self.dry_mass_ent.get()
            fuel_mass = self.fuel_mass_ent.get()
            Isp = self.Isp_ent.get()

            try:
                Isp = float(Isp)
                argument_list.remove(self.Isp_ent)

                dry_mass = float(dry_mass)
                argument_list.remove(self.dry_mass_ent)

                fuel_mass = float(fuel_mass)
                argument_list.remove(self.fuel_mass_ent)


                delta_v = calculate_delta_v(dry_mass, fuel_mass, Isp)

                self.last_answer = delta_v

                self.answer_lbl.config(text=f"\u0394v = {delta_v} m/s", foreground="black")

            except ValueError as err:
                self.answer_lbl.config(text="Fill all the entry boxes!", foreground="#ff0000")
                argument_list[0].focus()

        def write_exhaust_velocity():
            Isp = self.Isp2_ent.get()

            try:
                Isp = float(Isp)

                exhaust_velocity = calculate_exhaust_velocity(Isp)

                self.last_answer = exhaust_velocity

                self.answer_lbl.config(text=f"Exhaust Velocity = {exhaust_velocity} m/s", foreground="#000000")

            except ValueError:
                self.answer_lbl.config(text="Enter a value in the 'Specific Impulse' box!", foreground="#ff0000")

                self.Isp2_ent.focus()

        def write_required_fuel():
            argument_list = [self.Isp3_ent, self.target_delta_v_ent, self.dry_mass2_ent]

            Isp = self.Isp3_ent.get()
            target_delta_v = self.target_delta_v_ent.get()
            dry_mass = self.dry_mass2_ent.get()

            try:
                Isp = float(Isp)
                argument_list.remove(self.Isp3_ent)

                target_delta_v = float(target_delta_v)
                argument_list.remove(self.target_delta_v_ent)

                dry_mass = float(dry_mass)
                argument_list.remove(self.dry_mass2_ent)

                required_fuel = calculate_required_fuel(target_delta_v, dry_mass, Isp)

                self.last_answer = required_fuel

                self.answer_lbl.config(text=f"Required Fuel Mass = {required_fuel} kg", foreground="#000")

            except ValueError:
                self.answer_lbl.config(text="Fill all the entries!", foreground="#f00")
                argument_list[0].focus()

        def show_calculation_page(page_frame: Frame):
            page_frame.tkraise()

        # For Debug
        # self.config(relief=tk.SOLID)

        self.last_answer = 0

        self.title = Label(self, text= "Calculation Page", padding=25, style="Title.TLabel")
        self.input_validation = controller.register(digit_validation)

        calculation_choice = tk.StringVar(self, name='choice', value='delta_v')

        self.delta_v_radio = Radiobutton(self, text="\u0394v", variable=calculation_choice, value='delta_v', command=lambda : show_calculation_page(self.delta_v_frm))
        self.v_e_radio = Radiobutton(self, text="v_e", variable=calculation_choice, value='v_e', command=lambda : show_calculation_page(self.v_e_frm))
        self.required_fuel_radio = Radiobutton(self, text="required fuel", variable=calculation_choice, value='required_fuel', command=lambda : show_calculation_page(self.required_fuel_frm))

        # Delta_v calculation

        self.delta_v_frm = Frame(self, style="Calculation.TFrame")

        self.Isp_lbl = Label(self.delta_v_frm, text="Specific Impulse (in seconds)")
        self.Isp_ent = Entry(self.delta_v_frm, validate="key", validatecommand=(self.input_validation, "%P"))

        self.dry_mass_lbl = Label(self.delta_v_frm, text="Dry Mass (in kg)")
        self.dry_mass_ent = Entry(self.delta_v_frm, validate="key", validatecommand=(self.input_validation, "%P"))

        self.fuel_mass_lbl = Label(self.delta_v_frm, text="Fuel Mass (in kg)")
        self.fuel_mass_ent = Entry(self.delta_v_frm, validate="key", validatecommand=(self.input_validation, "%P"))

        self.delta_v_btn = Button(self.delta_v_frm, text="Calculate \u0394v ", command= write_delta_v_answer)

        # V_e calculations

        self.v_e_frm = Frame(self, style="Calculation.TFrame")

        self.Isp2_lbl = Label(self.v_e_frm, text="Specific Impulse (in seconds)")
        self.Isp2_ent = Entry(self.v_e_frm, validate="key", validatecommand=(self.input_validation, "%P"))

        self.exhaust_vel_btn = Button(self.v_e_frm, text="Calculate Exhaust Velocity", command=write_exhaust_velocity)

        # required fuel calculations

        self.required_fuel_frm = Frame(self, style="Calculation.TFrame")

        self.target_delta_v_lbl = Label(self.required_fuel_frm, text="Target \u0394v (in m/s)")
        self.target_delta_v_ent = Entry(self.required_fuel_frm, validate="key", validatecommand=(self.input_validation, "%P"))

        self.dry_mass2_lbl = Label(self.required_fuel_frm, text="Dry Mass (in kg)")
        self.dry_mass2_ent = Entry(self.required_fuel_frm, validate="key", validatecommand=(self.input_validation, "%P"))

        self.Isp3_lbl = Label(self.required_fuel_frm, text="Specific Impulse (in s)")
        self.Isp3_ent = Entry(self.required_fuel_frm, validate="key", validatecommand=(self.input_validation, "%P"))

        self.required_fuel_btn = Button(self.required_fuel_frm, text="Calculate required fuel", command=write_required_fuel)

        # main page widget

        self.answer_lbl = Label(self)

        self.info = Frame(self, relief=tk.SOLID, borderwidth=3)
        info_title = Label(self.info, text="Title", style="Subtitle.TLabel")
        self.info_mission = Label(self.info, text="Still nothing here")

        # grid setup
        # self.grid_columnconfigure(0, weight=1)
        self.delta_v_frm.grid(column=0, row=2, columnspan=3, sticky="nsew")
        self.v_e_frm.grid(column=0, row=2, columnspan=3, sticky="nsew")
        self.required_fuel_frm.grid(column=0, row=2, columnspan=3, sticky="nsew")

        self.delta_v_radio.invoke()

        # Widget placement (main frame)
        self.title.grid(column=0, row=0, padx= 20, pady=10, ipadx=0, ipady=0, columnspan=10, sticky="ew")

        self.delta_v_radio.grid(column=0, row=1)
        self.v_e_radio.grid(column=1, row=1)
        self.required_fuel_radio.grid(column=2, row=1)


        # delta_v widgets placement
        self.Isp_lbl.grid(column=0, row=1)
        self.Isp_ent.grid(column=1, row=1, padx= 20, pady=5)

        self.dry_mass_lbl.grid(padx= 20, pady=5, column=0, row=2)
        self.dry_mass_ent.grid(padx= 20, pady=5, column=1, row=2)

        self.fuel_mass_lbl.grid(padx= 20, pady=5, column=0, row=3)
        self.fuel_mass_ent.grid(padx= 20, pady=5, column=1, row=3)

        self.delta_v_btn.grid(column=0, row=4, columnspan=2)

        # v_e widgets placement
        
        self.Isp2_lbl.grid(column=0, row=0, padx=20, pady=5)
        self.Isp2_ent.grid(column=1, row=0, padx=20, pady=5)

        self.exhaust_vel_btn.grid(column=0, row=1, columnspan=2)

        # required fuel widgets placement

        self.target_delta_v_lbl.grid(column=0, row=0, padx=20, pady=5)
        self.target_delta_v_ent.grid(column=1, row=0, padx=20, pady=5)

        self.Isp3_lbl.grid(column=0, row=1, padx=20, pady=5)
        self.Isp3_ent.grid(column=1, row=1, padx=20, pady=5)

        self.dry_mass2_lbl.grid(column=0, row=2, padx=20, pady=5)
        self.dry_mass2_ent.grid(column=1, row=2, padx=20, pady=5)

        self.required_fuel_btn.grid(column=0, row=3, columnspan=2)

        # Answer label
        self.answer_lbl.grid(column=0, row=5, columnspan=3)

        # info widgets
        self.info.grid(column=4,  row=1, columnspan=10, rowspan=14, sticky="nsew")
        info_title.pack()
        self.info_mission.pack(fill="x")

class SimulationPage(Frame):
    def __init__(self, parent, controller) -> None:
        super().__init__(parent, padding= 10)
        self.parent = parent

        self.title = Label(self, text= "Simulation Page", padding=25, style="Title.TLabel")

        simulation = tk.Canvas(self, relief="groove", width=600, height=400, background="#ffffff")

        simulation.pack(fill=tk.BOTH, expand=True, side=tk.TOP)

class AnalysisPage(Frame):
    def __init__(self, parent, controller) -> None:
        super().__init__(parent, padding= 10)

        self.parent = parent

        welcome = Label(self, text= "This is the AnalysisPage and charts page")
        welcome.pack()

    def make_graph(self, figure):

        canvas = FigureCanvasTkAgg(figure, self.parent)

        canvas.draw()


#--------------------------- Main Project Functions -------------------------------------

def calculate_exhaust_velocity(Isp: float) -> float:
    """ Calculate the speed at which the propellant is expelled from the rocket's nozzle
    from its *specific impulse* **Isp** (in s).

    Parameters

    Isp: float

        The specific impulse of the rocket engine (s)

    Returns

    exhaust_velocity: float

        Propellant expel speed (m/s)
    """
    return Isp * g0

def calculate_delta_v(dry_mass: float, fuel_mass: float, Isp: float) -> float:
    """ Compute the total change in velocity (Delta v) the rocket can achieve when burning its entire supply of fuel.
    By using the *Tsiolkovsky Equation* or the *Ideal Rocket Equation*.

    Parameters
    
    dry_mass: float

        The mass of the empty rocket structure, engines, and payload combined (kg)

    fuel_mass: float

        The mass of the propellant/fuel loaded onto the rocket (kg)

    Isp: float

        The specific impulse of the rocket engine (s)
    """

    return calculate_exhaust_velocity(Isp) * log((fuel_mass + dry_mass) / dry_mass)

def calculate_required_fuel(target_delta_v: float, dry_mass: float, Isp: float) -> float:
    """ Calculate the mass of fuel (in kg) needed to get to the target delta_v speed wanted.
    
    Parameters

    target_delta_v: float

        The delta_v needed (in m/s)

    dry_mass: float

        The mass of the empty rocket structure, engines, and payload combined (kg)

    Isp: float

        The specific impulse of the rocket engine (s)
    """

    return dry_mass * (exp(target_delta_v / calculate_exhaust_velocity(Isp)) - 1)

def get_gravity_acceleration(height: float) -> float:
    return const.G.value * const.M_earth.value / (const.R_earth.value  + height) ** 2

def main():
    
    # Create the GUI window
    app = RocketApp()

    # Tkinter mainloop
    app.mainloop()

if __name__ == '__main__':
    main()