"""
Urban Air Pollution Analysis in India - Data Generation Module
Generates synthetic air quality data for major Indian cities
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

class IndianAirQualityDataGenerator:
    def __init__(self):
        # Major Indian cities with their characteristics
        self.cities = {
            'Delhi': {
                'base_pm25': 85,
                'base_pm10': 120,
                'base_no2': 45,
                'base_so2': 15,
                'base_co': 2.5,
                'base_o3': 35,
                'winter_factor': 1.8,  # Higher pollution in winter
                'monsoon_factor': 0.6,  # Lower pollution during monsoon
                'population_factor': 1.0  # Baseline
            },
            'Mumbai': {
                'base_pm25': 65,
                'base_pm10': 95,
                'base_no2': 40,
                'base_so2': 12,
                'base_co': 2.0,
                'base_o3': 30,
                'winter_factor': 1.3,
                'monsoon_factor': 0.7,
                'population_factor': 0.9
            },
            'Bangalore': {
                'base_pm25': 55,
                'base_pm10': 80,
                'base_no2': 35,
                'base_so2': 10,
                'base_co': 1.8,
                'base_o3': 28,
                'winter_factor': 1.2,
                'monsoon_factor': 0.8,
                'population_factor': 0.7
            },
            'Chennai': {
                'base_pm25': 50,
                'base_pm10': 75,
                'base_no2': 32,
                'base_so2': 8,
                'base_co': 1.6,
                'base_o3': 25,
                'winter_factor': 1.1,
                'monsoon_factor': 0.9,
                'population_factor': 0.6
            },
            'Kolkata': {
                'base_pm25': 75,
                'base_pm10': 110,
                'base_no2': 42,
                'base_so2': 18,
                'base_co': 2.2,
                'base_o3': 32,
                'winter_factor': 1.6,
                'monsoon_factor': 0.65,
                'population_factor': 0.8
            },
            'Hyderabad': {
                'base_pm25': 60,
                'base_pm10': 85,
                'base_no2': 38,
                'base_so2': 12,
                'base_co': 1.9,
                'base_o3': 30,
                'winter_factor': 1.4,
                'monsoon_factor': 0.75,
                'population_factor': 0.65
            }
        }
        
        # AQI calculation parameters (Indian standards)
        self.aqi_breakpoints = {
            'PM2.5': [(0, 30, 0, 50), (31, 60, 51, 100), (61, 90, 101, 200), 
                      (91, 120, 201, 300), (121, 250, 301, 400), (250, float('inf'), 401, 500)],
            'PM10': [(0, 50, 0, 50), (51, 100, 51, 100), (101, 250, 101, 200), 
                     (251, 350, 201, 300), (351, 430, 301, 400), (430, float('inf'), 401, 500)],
            'NO2': [(0, 40, 0, 50), (41, 80, 51, 100), (81, 180, 101, 200), 
                    (181, 280, 201, 300), (281, 400, 301, 400), (400, float('inf'), 401, 500)],
            'SO2': [(0, 40, 0, 50), (41, 80, 51, 100), (81, 380, 101, 200), 
                    (381, 800, 201, 300), (801, 1600, 301, 400), (1600, float('inf'), 401, 500)],
            'CO': [(0, 1.0, 0, 50), (1.1, 2.0, 51, 100), (2.1, 10, 101, 200), 
                   (10.1, 17, 201, 300), (17.1, 34, 301, 400), (34, float('inf'), 401, 500)],
            'O3': [(0, 50, 0, 50), (51, 100, 51, 100), (101, 168, 101, 200), 
                   (169, 208, 201, 300), (209, 748, 301, 400), (748, float('inf'), 401, 500)]
        }

    def calculate_aqi(self, pollutant, value):
        """Calculate AQI for a given pollutant and its value"""
        breakpoints = self.aqi_breakpoints.get(pollutant, [])
        
        for bp_low, bp_high, aqi_low, aqi_high in breakpoints:
            if bp_low <= value <= bp_high:
                aqi = ((aqi_high - aqi_low) / (bp_high - bp_low)) * (value - bp_low) + aqi_low
                return int(aqi)
        
        return 500  # Maximum AQI if value exceeds all breakpoints

    def get_seasonal_factor(self, month):
        """Get seasonal factor based on month"""
        if month in [12, 1, 2]:  # Winter
            return 'winter_factor'
        elif month in [6, 7, 8, 9]:  # Monsoon
            return 'monsoon_factor'
        else:  # Other months
            return 1.0

    def generate_weather_data(self, city, date):
        """Generate weather data for a city on a given date"""
        month = date.month
        
        # Temperature patterns (approximate for Indian cities)
        temp_patterns = {
            'Delhi': {'summer': (35, 45), 'winter': (8, 20), 'monsoon': (25, 35), 'other': (20, 30)},
            'Mumbai': {'summer': (30, 36), 'winter': (20, 30), 'monsoon': (25, 32), 'other': (25, 32)},
            'Bangalore': {'summer': (28, 35), 'winter': (15, 25), 'monsoon': (20, 28), 'other': (20, 28)},
            'Chennai': {'summer': (32, 40), 'winter': (22, 30), 'monsoon': (28, 35), 'other': (25, 32)},
            'Kolkata': {'summer': (32, 38), 'winter': (12, 25), 'monsoon': (26, 32), 'other': (22, 30)},
            'Hyderabad': {'summer': (35, 42), 'winter': (18, 28), 'monsoon': (25, 32), 'other': (25, 32)}
        }
        
        # Determine season
        if month in [4, 5]:
            season = 'summer'
        elif month in [12, 1, 2]:
            season = 'winter'
        elif month in [6, 7, 8, 9]:
            season = 'monsoon'
        else:
            season = 'other'
        
        temp_range = temp_patterns[city][season]
        temperature = np.random.uniform(temp_range[0], temp_range[1])
        
        # Humidity patterns
        if month in [6, 7, 8, 9]:  # Monsoon
            humidity = np.random.uniform(70, 90)
        elif month in [4, 5]:  # Summer
            humidity = np.random.uniform(30, 60)
        else:
            humidity = np.random.uniform(40, 70)
        
        # Wind speed (affects pollution dispersion)
        wind_speed = np.random.exponential(3) + 1  # Usually 1-10 km/h
        wind_speed = min(wind_speed, 15)
        
        return temperature, humidity, wind_speed

    def generate_data(self, start_date='2022-01-01', end_date='2024-12-31', frequency='daily'):
        """Generate synthetic air quality data for Indian cities"""
        
        print("Generating synthetic air quality data for Indian cities...")
        
        # Create date range
        date_range = pd.date_range(start=start_date, end=end_date, freq='D')
        
        all_data = []
        
        for city, city_params in self.cities.items():
            print(f"Generating data for {city}...")
            
            for date in date_range:
                # Get seasonal factor
                seasonal_factor_key = self.get_seasonal_factor(date.month)
                if isinstance(seasonal_factor_key, str):
                    seasonal_factor = city_params[seasonal_factor_key]
                else:
                    seasonal_factor = seasonal_factor_key
                
                # Generate weather data
                temperature, humidity, wind_speed = self.generate_weather_data(city, date)
                
                # Wind factor (higher wind speed reduces pollution)
                wind_factor = 1 / (1 + wind_speed * 0.1)
                
                # Weekend factor (slightly lower pollution on weekends)
                weekend_factor = 0.85 if date.weekday() >= 5 else 1.0
                
                # Add daily variation
                daily_variation = np.random.uniform(0.7, 1.3)
                
                # Calculate combined factor
                combined_factor = seasonal_factor * wind_factor * weekend_factor * daily_variation
                
                # Generate pollutant values
                pm25 = max(0, city_params['base_pm25'] * combined_factor + np.random.normal(0, 10))
                pm10 = max(0, city_params['base_pm10'] * combined_factor + np.random.normal(0, 15))
                no2 = max(0, city_params['base_no2'] * combined_factor + np.random.normal(0, 5))
                so2 = max(0, city_params['base_so2'] * combined_factor + np.random.normal(0, 3))
                co = max(0, city_params['base_co'] * combined_factor + np.random.normal(0, 0.5))
                o3 = max(0, city_params['base_o3'] * combined_factor + np.random.normal(0, 5))
                
                # Calculate individual AQIs
                aqi_pm25 = self.calculate_aqi('PM2.5', pm25)
                aqi_pm10 = self.calculate_aqi('PM10', pm10)
                aqi_no2 = self.calculate_aqi('NO2', no2)
                aqi_so2 = self.calculate_aqi('SO2', so2)
                aqi_co = self.calculate_aqi('CO', co)
                aqi_o3 = self.calculate_aqi('O3', o3)
                
                # Overall AQI is the maximum of all pollutant AQIs
                overall_aqi = max(aqi_pm25, aqi_pm10, aqi_no2, aqi_so2, aqi_co, aqi_o3)
                
                # AQI category
                if overall_aqi <= 50:
                    aqi_category = 'Good'
                elif overall_aqi <= 100:
                    aqi_category = 'Satisfactory'
                elif overall_aqi <= 200:
                    aqi_category = 'Moderate'
                elif overall_aqi <= 300:
                    aqi_category = 'Poor'
                elif overall_aqi <= 400:
                    aqi_category = 'Very Poor'
                else:
                    aqi_category = 'Severe'
                
                # Create data row
                row = {
                    'Date': date,
                    'City': city,
                    'PM2.5': round(pm25, 2),
                    'PM10': round(pm10, 2),
                    'NO2': round(no2, 2),
                    'SO2': round(so2, 2),
                    'CO': round(co, 2),
                    'O3': round(o3, 2),
                    'AQI': overall_aqi,
                    'AQI_Category': aqi_category,
                    'Temperature': round(temperature, 1),
                    'Humidity': round(humidity, 1),
                    'Wind_Speed': round(wind_speed, 1),
                    'Month': date.month,
                    'Year': date.year,
                    'Season': self.get_season_name(date.month),
                    'Weekday': date.strftime('%A'),
                    'Is_Weekend': date.weekday() >= 5
                }
                
                all_data.append(row)
        
        # Create DataFrame
        df = pd.DataFrame(all_data)
        print(f"Generated {len(df)} records for {len(self.cities)} cities")
        
        return df

    def get_season_name(self, month):
        """Get season name from month number"""
        if month in [12, 1, 2]:
            return 'Winter'
        elif month in [3, 4, 5]:
            return 'Summer'
        elif month in [6, 7, 8, 9]:
            return 'Monsoon'
        else:
            return 'Post-Monsoon'

    def save_data(self, df, filename='indian_air_quality_data.csv'):
        """Save generated data to CSV file"""
        filepath = f"data/{filename}"
        df.to_csv(filepath, index=False)
        print(f"Data saved to {filepath}")
        return filepath

if __name__ == "__main__":
    # Generate data
    generator = IndianAirQualityDataGenerator()
    data = generator.generate_data()
    
    # Save data
    generator.save_data(data)
    
    # Display basic statistics
    print("\n=== Data Summary ===")
    print(f"Total records: {len(data)}")
    print(f"Date range: {data['Date'].min()} to {data['Date'].max()}")
    print(f"Cities: {', '.join(data['City'].unique())}")
    print("\n=== AQI Distribution ===")
    print(data['AQI_Category'].value_counts())
    print("\n=== Average AQI by City ===")
    print(data.groupby('City')['AQI'].mean().round(1).sort_values(ascending=False))