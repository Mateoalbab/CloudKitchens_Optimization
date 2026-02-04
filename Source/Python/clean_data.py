import pandas as pd
import os

def clean_kitchen_data():
    # --- DYNAMIC PATH CONFIGURATION ---
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(current_dir, "..", ".."))
    
    raw_path = os.path.join(project_root, 'Data', 'Raw', 'cloudkitchens_raw_data.csv')
    processed_dir = os.path.join(project_root, 'Data', 'Processed')
    
    if not os.path.exists(processed_dir):
        os.makedirs(processed_dir)

    print(f"📖 Reading raw data from: {raw_path}...")
    
    if not os.path.exists(raw_path):
        print(f"❌ Error: File not found at {raw_path}. Run generator first.")
        return

    df = pd.read_csv(raw_path)
    initial_count = len(df)

    # Convert columns to datetime
    time_cols = ['created_at', 'ready_at', 'picked_up_at']
    for col in time_cols:
        df[col] = pd.to_datetime(df[col])

    # --- STRATEGIC CLEANING PROCESS ---

    # 1. Remove records with null values in delivery (incomplete orders)
    df = df.dropna(subset=['picked_up_at'])

    # 2. Correct chronological integrity (Created < Ready < Picked Up)
    df = df[(df['ready_at'] > df['created_at']) & (df['picked_up_at'] > df['ready_at'])]

    # 3. Remove prep outliers (Rule: Max 2 hours in kitchen)
    df['temp_prep_delta'] = (df['ready_at'] - df['created_at']).dt.total_seconds() / 60
    df = df[df['temp_prep_delta'] < 120]

    # --- METRIC CALCULATION (Base KPIs) ---
    
    # Preparation Time (Mins)
    df['prep_time_mins'] = round((df['ready_at'] - df['created_at']).dt.total_seconds() / 60, 2)
    
    # Handover Wait Time (Mins) - Vital for Calle 80 analysis
    df['handover_wait_mins'] = round((df['picked_up_at'] - df['ready_at']).dt.total_seconds() / 60, 2)
    
    # Total Cycle Time
    df['total_cycle_time_mins'] = df['prep_time_mins'] + df['handover_wait_mins']

    # --- SAVE PROCESSED DATA ---
    output_path = os.path.join(processed_dir, 'cloudkitchens_clean_data.csv')
    df_final = df.drop(columns=['temp_prep_delta'])
    df_final.to_csv(output_path, index=False)

    # --- OPERATIONAL SUMMARY ---
    final_count = len(df_final)
    print("-" * 40)
    print(f"✅ CLEANING COMPLETED")
    print(f"Processed rows: {initial_count}")
    print(f"Final valid rows: {final_count}")
    print(f"Data cleanup percentage: {round(100 - (final_count/initial_count*100), 2)}%")
    print(f"📁 Destination: {output_path}")
    print("-" * 40)

if __name__ == "__main__":
    clean_kitchen_data()