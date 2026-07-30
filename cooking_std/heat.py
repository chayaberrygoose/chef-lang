"""
chef-lang Thermal Standard Library
cooking_std/heat.py
"""

class Rate:
    """Defines the relative speed/gradient of thermal transfer."""
    SLOW = "SLOW"
    MEDIUM = "MEDIUM"
    FAST = "FAST"

class Method:
    """Defines standard thermal transformation procedures."""
    SAUTE = "SAUTE"
    SEAR = "SEAR"
    BOIL = "BOIL"
    SIMMER = "SIMMER"
    REDUCE = "REDUCE"

class heat:
    """Provides interfaces for thermal energy transfer to ingredients in cookware."""
    
    @staticmethod
    def skillet(material="stainless_steel"):
        """Returns a simulated cookware instance with temperature-control properties."""
        print(f"[THERMAL] Initializing {material} cookware.")
        return CookwareInstance(name=material)

class CookwareInstance:
    def __init__(self, name):
        self.name = name
        self.contents = []
        self.temperature = 20.0 # Ambient starting temp

    def add(self, items):
        if isinstance(items, list):
            self.contents.extend(items)
            print(f"[CONTAINER] Added ingredients: {', '.join(items)} to {self.name}.")
        else:
            self.contents.append(items)
            print(f"[CONTAINER] Added ingredient: {items} to {self.name}.")

    def heat_to(self, target_temp="150C", speed=Rate.MEDIUM):
        print(f"[THERMAL] Elevating {self.name} temperature to {target_temp} via {speed} gradient.")
        self.temperature = float(target_temp.replace("C", ""))

    def execute_process(self, technique, duration, target_temp=None, agitation=None):
        if target_temp:
            self.temperature = float(target_temp.replace("C", ""))
        print(f"[PROCESS] Executing {technique} in {self.name} for {duration} (Temp: {self.temperature}C, Agitation: {agitation}).")

    def reduce(self, target_volume, agitation):
        print(f"[PROCESS] Boiling off solvent to achieve a targeted residual volume of {target_volume} (Agitation: {agitation}).")

    def kill_heat(self):
        print(f"[THERMAL] Disconnecting active heat transfer to {self.name}. Initiating passive cooling.")

    def harvest(self, product_class="Sauce"):
        print(f"[HARVEST] Siphoning resulting mixture from {self.name} as a compiled {product_class} instance.")
        return f"compiled_{product_class}_instance"
