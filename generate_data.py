import pandas as pd
import numpy as np
import uuid
from datetime import datetime, timedelta

def generate_marketing_data(num_users=5000):
    channels = ['Organic Search', 'Social Media', 'Paid Search', 'Email Marketing', 'Referral']
    stages = ['Visitor', 'Lead', 'MQL', 'SQL', 'Customer']
    
    # Conversion probabilities for each stage
    # Visitor -> Lead: 40%
    # Lead -> MQL: 60%
    # MQL -> SQL: 50%
    # SQL -> Customer: 30%
    
    data = []
    start_date = datetime(2025, 1, 1)
    
    for _ in range(num_users):
        user_id = str(uuid.uuid4())[:8]
        channel = np.random.choice(channels, p=[0.3, 0.25, 0.2, 0.15, 0.1])
        
        # Visitor Stage
        ts = start_date + timedelta(days=np.random.randint(0, 30), hours=np.random.randint(0, 24))
        data.append([user_id, 'Visitor', ts, channel])
        
        # Lead Stage (40% conversion)
        if np.random.random() < 0.4:
            ts += timedelta(hours=np.random.randint(1, 48))
            data.append([user_id, 'Lead', ts, channel])
            
            # MQL Stage (60% conversion from Lead)
            if np.random.random() < 0.6:
                ts += timedelta(days=np.random.randint(1, 5))
                data.append([user_id, 'MQL', ts, channel])
                
                # SQL Stage (50% conversion from MQL)
                if np.random.random() < 0.5:
                    ts += timedelta(days=np.random.randint(1, 3))
                    data.append([user_id, 'SQL', ts, channel])
                    
                    # Customer Stage (30% conversion from SQL)
                    if np.random.random() < 0.3:
                        ts += timedelta(days=np.random.randint(1, 10))
                        data.append([user_id, 'Customer', ts, channel])

    df = pd.DataFrame(data, columns=['user_id', 'stage', 'timestamp', 'channel'])
    return df

if __name__ == "__main__":
    df = generate_marketing_data()
    df.to_csv('marketing_data.csv', index=False)
    print(f"Generated {len(df)} rows of funnel data.")
