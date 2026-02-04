import pandas as pd
import numpy as np
import random
import os
from datetime import datetime, timedelta

def generate_strategic_raw_data(num_records=40000):
    # --- DYNAMIC PATH CONFIGURATION ---
    # Detects the script location to navigate the repository
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Go up two levels to reach project root, then down to Data/Raw
    project_root = os.path.abspath(os.path.join(current_dir, "..", ".."))
    output_dir = os.path.join(project_root, 'Data', 'Raw')

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Folder created: {output_dir}")

    # 1. Expanded brand list (22 brands for total realism)
    brands = [
        'Leños y Carbón', 'Sierra Nevada', 'El Corral', 'Don Benítez', 'Gordo Burger',
        'Frisby', 'Crepes & Waffles (Artisan)', 'Home Burgers', 'Pizzas del Perro Negro',
        'Sushi Rail', 'Tacos del Gordo', 'Wok to Walk', 'McDonald\'s', 'KFC',
        'Burger King', 'Subway', 'Papa John\'s', 'Domino\'s Pizza', 'Presto',
        'Totto\'s Pizza', 'Chef Burger', 'Sr. Wok'
    ]
    
    kitchens = ['Chapinero', 'Cedritos', 'Calle 80', 'Chicó']
    channels = ['Rappi', 'iFood', 'Directo']
    
    data = []
    # Simulating the last quarter
    start_period = datetime(2025, 11, 1)

    print(f"🚀 Generating {num_records} records...")

    for i in range(num_records):
        brand = random.choice(brands)
        kitchen = random.choice(kitchens)
        channel = random.choice(channels)
        
        # --- TIME LOGIC ---
        created_at = start_period + timedelta(
            days=random.randint(0, 90),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        )
        
        # Prep Time: Average 18 min with 5 min deviation
        prep_time_mins = random.normalvariate(18, 5)
        ready_at = created_at + timedelta(minutes=max(5, prep_time_mins))
        
        # Handover Time (Driver Wait): 5-15 min
        wait_time_mins = random.uniform(5, 15)
        # STRATEGIC FACTOR: Calle 80 has a logistical bottleneck (KPI 3)
        if kitchen == 'Calle 80':
            wait_time_mins += random.uniform(12, 25)
            
        picked_up_at = ready_at + timedelta(minutes=wait_time_mins)

        # --- DIRT INJECTION (For the cleaning script) ---
        dice = random.random()
        if dice < 0.15: 
            # Error A: Negative prep time
            ready_at = created_at - timedelta(minutes=random.randint(5, 20))
        elif dice < 0.30:
            # Error B: Null picked_up (Canceled orders)
            picked_up_at = None
        elif dice < 0.45:
            # Error C: Outliers (Prep time over 12 hours)
            ready_at = created_at + timedelta(hours=random.randint(12, 24))

        data.append({
            'order_id': f'CK-{100000 + i}',
            'brand_name': brand,
            'kitchen_id': kitchen,
            'channel': channel,
            'created_at': created_at,
            'ready_at': ready_at,
            'picked_up_at': picked_up_at,
            'total_value': round(random.uniform(25000, 150000), 0)
        })

    # Save to path with clean name
    df = pd.DataFrame(data)
    file_path = os.path.join(output_dir, 'cloudkitchens_raw_data.csv')
    df.to_csv(file_path, index=False)
    
    print(f"✅ Final file saved at: {file_path}")
    return df

if __name__ == "__main__":
    generate_strategic_raw_data(40000)