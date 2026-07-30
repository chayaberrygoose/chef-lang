# chef-lang: The Programmatic Culinary Specification (`recipes-as-code`)

> *Waving equations at students is not the same as getting a Python interpreter to accept them. Let's apply that same logical rigor to the kitchen.*

---

## 🍳 What is chef-lang?

Human cooking instructions (recipes) are historically written in vague, highly non-standardized natural languages. Terms like *"pinch of salt,"* *"sauté until translucent,"* or *"dice finely"* are highly open to interpretation, leading to high failure rates, lack of reproducibility, and an absolute block on machine automation.

**chef-lang** is an open-source, modular, object-oriented Domain Specific Language (DSL) that treats the kitchen as an execution environment, food preparation as a compiled runtime sequence, and the human or smart appliance as a physical hardware driver.

By treating recipes as code, we can make cooking **modular**, **forkable**, and **machine-agnostic**.

---

## 🧩 Core Architecture

The `chef-lang` platform is structured into three discrete, decoupled layers:

1. **The Recipe Layer (High-Level DSL):** Clean, syntactically valid Python scripts. It defines required dependencies (ingredients, cookware) and the sequential steps of the recipe.
2. **The Technique Layer (Standard Library Contracts):** Standardizes mechanical (`cooking_std.cut`), thermal (`cooking_std.heat`), and chemical (`cooking_std.mix`) transformations into machine-readable parameters (e.g. target dimensions, exact temperatures, and agitation speeds).
3. **The Execution Layer (Physical Drivers):** The "black box" that compiles the recipe script into physical commands. 
   - **`[HUMAN_AS_AGENT]` Driver:** Compiles into step-by-step terminal instructions or Requests for Action (RFAs) for manual preparation.
   - **`[API_DROPIN]` Driver:** Compiles into direct, asynchronous API calls to connected smart-appliances (smart stoves, scales, mixers, or robotic arms).

---

## 📜 Syntax Specification (An Example)

Here is a classic **Mirepoix-based Pan Sauce** written in `chef-lang` (located in `recipes/pan_sauce.py`):

```python
from cooking_std.cut import cut
from cooking_std.heat import heat, Rate, Method
from cooking_std.mix import mix, Agitation, Method as MixMethod

def compile_pan_sauce(
    skillet: HeavySkillet,
    onion: Onion(weight="150g"),
    carrot: Carrot(weight="75g"),
    celery: Celery(weight="75g"),
    oil: OliveOil(volume="15ml"),
    wine: RedWine(volume="120ml"),
    stock: BeefStock(volume="240ml"),
    cold_butter: Butter(weight="30g")
) -> PanSauce:
    
    # 1. MECHANICAL PREPARATION (Pre-processing)
    onion_diced  = cut.dice(onion, size="4mm")
    carrot_diced = cut.dice(carrot, size="4mm")
    celery_diced = cut.dice(celery, size="4mm")
    
    # 2. THERMAL SAUTÉ (Sweating Aromatics)
    skillet.add(oil)
    skillet.heat_to(target_temp="160C", speed=Rate.MEDIUM)
    skillet.add([onion_diced, carrot_diced, celery_diced])
    skillet.execute_process(
        technique=Method.SAUTE,
        duration="8min",
        target_temp="140C",
        agitation=Agitation.INTERVAL_45S
    )
    
    # 3. EXTRACTION (Deglazing & Reduction)
    skillet.add(wine)
    skillet.heat_to(target_temp="100C", speed=Rate.FAST)
    skillet.reduce(target_volume="30ml", agitation=Agitation.CONTINUOUS_SLOW)
    
    skillet.add(stock)
    skillet.reduce(target_volume="120ml", agitation=Agitation.INTERVAL_60S)
    
    # 4. EMULSIFICATION (Monter au Beurre)
    skillet.kill_heat() # Prevent phase transition / splitting
    skillet.add(cold_butter)
    skillet.execute_process(
        technique=MixMethod.WHISK,
        duration="2min",
        agitation=Agitation.FAST,
        target_temp="60C"
    )
    
    return skillet.harvest(product_class=PanSauce)
```

---

## 🛠️ The Standard Library

* **`cooking_std.cut`:** Abstracts mechanical preparation. Standardizes parameters for `dice(size)`, `slice(thickness)`, and `mince()`, mapping words to physical dimensions (e.g. 4mm cubic).
* **`cooking_std.heat`:** Abstracts thermal energy transfer. Manages cookware initialization, temperature targets, heat gradients (`SLOW`, `MEDIUM`, `FAST`), and processes (`SAUTE`, `SEAR`, `REDUCE`).
* **`cooking_std.mix`:** Abstracts chemical and homogenization processes. Defines agitation frequencies (`INTERVAL_60S`, `CONTINUOUS_SLOW`, `FAST`) and techniques (`WHISK`, `FOLD`, `EMULSIFY`).

---

## 🚀 The Future: Kitchen Automation OS

By defining cooking as a series of standardized API contracts (`cut.dice()`, `heat.skillet()`), **chef-lang** provides the foundational operating system layer for the smart kitchen of the future. 

Whether an instruction is read by a human chef, automated by smart-home appliances, or executed by a multi-axis robotic arm, the high-level recipe file remains identical. Any hardware developer can write an open-source `chef-lang` driver for their appliance, enabling it to download and cook any recipe in the repository perfectly on the first run.

---

## 🤝 Collaborative Contributing & Forking

We encourage programmers and culinary enthusiasts to contribute:
* **Fork & Swap:** Want a vegan version? Fork the repository, swap `Butter` out for `OliveOil`, and submit a pull request!
* **Write standard libraries:** Help build drivers for standard appliances (smart ovens, scales).
* **Add Recipes:** Add your favorite dishes in clean, compiler-checked `chef-lang` syntax under the `recipes/` directory.

---

### 📜 License
`chef-lang` is open-source software licensed under the MIT License.
