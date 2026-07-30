#!/usr/bin/env python3
"""
Standard Mirepoix-based Pan Sauce
Path: recipes/pan_sauce.py
Compiled using: chef-lang-1.0
"""

import sys
import os

# Append the parent directory to the path so we can resolve imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cooking_std.cut import cut
from cooking_std.heat import heat, Rate, Method
from cooking_std.mix import mix, Agitation, Method as MixMethod

def compile_pan_sauce(
    onion_weight="150g",
    carrot_weight="75g",
    celery_weight="75g",
    oil_volume="15ml",
    wine_volume="120ml",
    stock_volume="240ml",
    butter_weight="30g"
):
    print("=" * 80)
    print(f"            CHEF-LANG COMPILER: Initializing Pan Sauce Compilation")
    print("=" * 80)
    
    # Declare input instances (ingredients represented as strings)
    onion = f"Onion({onion_weight})"
    carrot = f"Carrot({carrot_weight})"
    celery = f"Celery({celery_weight})"
    oil = f"OliveOil({oil_volume})"
    wine = f"RedWine({wine_volume})"
    stock = f"BeefStock({stock_volume})"
    cold_butter = f"ColdButter({butter_weight})"
    
    # --------------------------------------------------------------------------
    # STAGE 1: MECHANICAL PREPARATION (Pre-processing)
    # --------------------------------------------------------------------------
    print("\n[SCRIBER] Entering Stage 1: Mechanical Pre-Processing...")
    onion_diced  = cut.dice(onion, size="4mm")
    carrot_diced = cut.dice(carrot, size="4mm")
    celery_diced = cut.dice(celery, size="4mm")
    
    # --------------------------------------------------------------------------
    # STAGE 2: THERMAL mirepoix (Sauté Phase)
    # --------------------------------------------------------------------------
    print("\n[SCRIBER] Entering Stage 2: Sauté and Sweating Aromatics...")
    skillet = heat.skillet(material="heavy_cast_iron")
    skillet.add(oil)
    skillet.heat_to(target_temp="160C", speed=Rate.MEDIUM)
    
    # Add aromatics and sauté
    skillet.add([onion_diced, carrot_diced, celery_diced])
    skillet.execute_process(
        technique=Method.SAUTE,
        duration="8min",
        target_temp="140C",
        agitation=Agitation.INTERVAL_45S
    )
    
    # --------------------------------------------------------------------------
    # STAGE 3: CHEMICAL EXTRACTION (Deglazing & Reduction)
    # --------------------------------------------------------------------------
    print("\n[SCRIBER] Entering Stage 3: Chemical Deglaze and Volume Reduction...")
    # Deglaze with red wine, dissolving pan fond
    skillet.add(wine)
    skillet.heat_to(target_temp="100C", speed=Rate.FAST)
    skillet.reduce(target_volume="30ml", agitation=Agitation.CONTINUOUS_SLOW)
    
    # Incorporate stock and reduce further to enrich gelatin density
    skillet.add(stock)
    skillet.reduce(target_volume="120ml", agitation=Agitation.INTERVAL_60S)
    
    # --------------------------------------------------------------------------
    # STAGE 4: EMULSIFICATION (Mounting the Sauce)
    # --------------------------------------------------------------------------
    print("\n[SCRIBER] Entering Stage 4: Monter au Beurre (Emulsification Phase)...")
    # Kill the active heat to prevent splitting
    skillet.kill_heat()
    
    # Mount with cold butter chunks
    skillet.add(cold_butter)
    skillet.execute_process(
        technique=MixMethod.WHISK,
        duration="2min",
        agitation=Agitation.FAST,
        target_temp="60C" # Maintain emulsification limits
    )
    
    # Harvest the compiled product
    pan_sauce = skillet.harvest(product_class="PanSauce")
    print("\n" + "=" * 80)
    print(f"SUCCESS: Resulting Output Class: {pan_sauce}")
    print("=" * 80)
    return pan_sauce

if __name__ == "__main__":
    compile_pan_sauce()
