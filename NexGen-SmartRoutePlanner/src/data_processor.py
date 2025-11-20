import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self):
        self.data_path = "data/"
    
    def load_sample_data(self):
        """Create sample data for demonstration"""
        # Sample orders data
        orders_data = {
            'order_id': range(1, 51),
            'customer_segment': np.random.choice(['Enterprise', 'SMB', 'Individual'], 50),
            'priority': np.random.choice(['Express', 'Standard', 'Economy'], 50),
            'product_category': np.random.choice(['Electronics', 'Fashion', 'Food', 'Healthcare'], 50),
            'order_value': np.random.randint(1000, 10000, 50),
            'distance_km': np.random.randint(50, 500, 50)
        }
        
        return pd.DataFrame(orders_data)
    
    def calculate_business_metrics(self, df):
        """Calculate key business metrics"""
        metrics = {
            'total_orders': len(df),
            'avg_order_value': df['order_value'].mean(),
            'express_orders': len(df[df['priority'] == 'Express']),
            'enterprise_customers': len(df[df['customer_segment'] == 'Enterprise'])
        }
        return metrics