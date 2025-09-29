"""
Urban Air Pollution Analysis in India - Exploratory Data Analysis Module
Comprehensive EDA functions for analyzing air quality patterns
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

class AirQualityEDA:
    def __init__(self, data_path=None, dataframe=None):
        """Initialize EDA class with data"""
        if dataframe is not None:
            self.df = dataframe
        elif data_path:
            self.df = pd.read_csv(data_path)
            self.df['Date'] = pd.to_datetime(self.df['Date'])
        else:
            raise ValueError("Either data_path or dataframe must be provided")
        
        # Set style for matplotlib
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
        
    def basic_info(self):
        """Display basic information about the dataset"""
        print("=== DATASET OVERVIEW ===")
        print(f"Dataset shape: {self.df.shape}")
        print(f"Date range: {self.df['Date'].min()} to {self.df['Date'].max()}")
        print(f"Cities covered: {', '.join(sorted(self.df['City'].unique()))}")
        print(f"Total days of data: {self.df['Date'].nunique()}")
        
        print("\n=== DATA TYPES ===")
        print(self.df.dtypes)
        
        print("\n=== MISSING VALUES ===")
        missing = self.df.isnull().sum()
        if missing.sum() == 0:
            print("No missing values found!")
        else:
            print(missing[missing > 0])
        
        print("\n=== BASIC STATISTICS ===")
        numeric_cols = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'AQI', 'Temperature', 'Humidity', 'Wind_Speed']
        print(self.df[numeric_cols].describe().round(2))
        
        return self.df.info()

    def aqi_analysis(self):
        """Analyze AQI patterns and distributions"""
        print("=== AQI ANALYSIS ===")
        
        # AQI category distribution
        print("\n1. Overall AQI Category Distribution:")
        aqi_dist = self.df['AQI_Category'].value_counts()
        print(aqi_dist)
        print(f"Percentage distribution:\n{(aqi_dist/len(self.df)*100).round(2)}")
        
        # City-wise average AQI
        print("\n2. City-wise Average AQI:")
        city_aqi = self.df.groupby('City')['AQI'].agg(['mean', 'median', 'std']).round(2)
        city_aqi = city_aqi.sort_values('mean', ascending=False)
        print(city_aqi)
        
        # Monthly AQI trends
        print("\n3. Monthly AQI Patterns:")
        monthly_aqi = self.df.groupby('Month')['AQI'].mean().round(2)
        print(monthly_aqi)
        
        # Seasonal AQI patterns
        print("\n4. Seasonal AQI Patterns:")
        seasonal_aqi = self.df.groupby('Season')['AQI'].mean().round(2)
        print(seasonal_aqi)
        
        return city_aqi, monthly_aqi, seasonal_aqi

    def pollutant_correlation_analysis(self):
        """Analyze correlations between pollutants"""
        print("=== POLLUTANT CORRELATION ANALYSIS ===")
        
        pollutants = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3']
        correlation_matrix = self.df[pollutants].corr()
        
        print("\nCorrelation Matrix:")
        print(correlation_matrix.round(3))
        
        # Find highly correlated pairs
        print("\nHighly Correlated Pollutant Pairs (>0.7):")
        for i in range(len(pollutants)):
            for j in range(i+1, len(pollutants)):
                corr_val = correlation_matrix.iloc[i, j]
                if abs(corr_val) > 0.7:
                    print(f"{pollutants[i]} - {pollutants[j]}: {corr_val:.3f}")
        
        return correlation_matrix

    def weather_pollution_relationship(self):
        """Analyze relationship between weather and pollution"""
        print("=== WEATHER-POLLUTION RELATIONSHIP ===")
        
        weather_vars = ['Temperature', 'Humidity', 'Wind_Speed']
        pollutants = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'AQI']
        
        # Calculate correlations
        weather_pollution_corr = self.df[weather_vars + pollutants].corr().loc[weather_vars, pollutants]
        print("\nWeather-Pollution Correlations:")
        print(weather_pollution_corr.round(3))
        
        # Analyze by season
        print("\nSeasonal Weather-Pollution Patterns:")
        for season in self.df['Season'].unique():
            season_data = self.df[self.df['Season'] == season]
            avg_aqi = season_data['AQI'].mean()
            avg_temp = season_data['Temperature'].mean()
            avg_humidity = season_data['Humidity'].mean()
            avg_wind = season_data['Wind_Speed'].mean()
            
            print(f"{season}: AQI={avg_aqi:.1f}, Temp={avg_temp:.1f}°C, "
                  f"Humidity={avg_humidity:.1f}%, Wind={avg_wind:.1f} km/h")
        
        return weather_pollution_corr

    def temporal_analysis(self):
        """Analyze temporal patterns in air quality"""
        print("=== TEMPORAL ANALYSIS ===")
        
        # Year-over-year trends
        print("\n1. Year-over-Year AQI Trends:")
        yearly_aqi = self.df.groupby(['Year', 'City'])['AQI'].mean().unstack().round(2)
        print(yearly_aqi)
        
        # Day of week patterns
        print("\n2. Day of Week Patterns:")
        weekday_aqi = self.df.groupby('Weekday')['AQI'].mean()
        # Reorder days
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        weekday_aqi = weekday_aqi.reindex(day_order)
        print(weekday_aqi.round(2))
        
        # Weekend vs Weekday
        print("\n3. Weekend vs Weekday Comparison:")
        weekend_comparison = self.df.groupby(['City', 'Is_Weekend'])['AQI'].mean().unstack()
        weekend_comparison.columns = ['Weekday', 'Weekend']
        weekend_comparison['Difference'] = weekend_comparison['Weekend'] - weekend_comparison['Weekday']
        print(weekend_comparison.round(2))
        
        return yearly_aqi, weekday_aqi, weekend_comparison

    def extreme_pollution_events(self):
        """Identify and analyze extreme pollution events"""
        print("=== EXTREME POLLUTION EVENTS ===")
        
        # Define thresholds
        severe_threshold = 400  # Severe AQI
        very_poor_threshold = 300  # Very Poor AQI
        
        severe_days = self.df[self.df['AQI'] >= severe_threshold]
        very_poor_days = self.df[self.df['AQI'] >= very_poor_threshold]
        
        print(f"\n1. Severe Pollution Days (AQI >= {severe_threshold}): {len(severe_days)}")
        if len(severe_days) > 0:
            print("City-wise Severe Days:")
            print(severe_days['City'].value_counts())
            print("\nMonthly Distribution of Severe Days:")
            print(severe_days['Month'].value_counts().sort_index())
        
        print(f"\n2. Very Poor+ Pollution Days (AQI >= {very_poor_threshold}): {len(very_poor_days)}")
        if len(very_poor_days) > 0:
            print("City-wise Very Poor+ Days:")
            print(very_poor_days['City'].value_counts())
        
        # Top 10 worst pollution days
        print("\n3. Top 10 Worst Pollution Days:")
        worst_days = self.df.nlargest(10, 'AQI')[['Date', 'City', 'AQI', 'AQI_Category', 'PM2.5', 'PM10']]
        print(worst_days)
        
        return severe_days, very_poor_days, worst_days

    def city_comparison(self):
        """Compare cities across different metrics"""
        print("=== CITY COMPARISON ===")
        
        # Calculate city statistics
        city_stats = self.df.groupby('City').agg({
            'AQI': ['mean', 'median', 'std', 'max'],
            'PM2.5': 'mean',
            'PM10': 'mean',
            'NO2': 'mean',
            'SO2': 'mean',
            'CO': 'mean',
            'O3': 'mean',
            'Temperature': 'mean',
            'Humidity': 'mean',
            'Wind_Speed': 'mean'
        }).round(2)
        
        # Flatten column names
        city_stats.columns = [f"{col[0]}_{col[1]}" if col[1] != '' else col[0] for col in city_stats.columns]
        
        print("\nComprehensive City Statistics:")
        print(city_stats)
        
        # Rank cities by different criteria
        print("\n=== CITY RANKINGS ===")
        rankings = pd.DataFrame({
            'Avg_AQI_Rank': city_stats['AQI_mean'].rank(ascending=True).astype(int),
            'PM2.5_Rank': city_stats['PM2.5_mean'].rank(ascending=True).astype(int),
            'PM10_Rank': city_stats['PM10_mean'].rank(ascending=True).astype(int),
            'Overall_Score': (city_stats['AQI_mean'].rank(ascending=True) + 
                            city_stats['PM2.5_mean'].rank(ascending=True) + 
                            city_stats['PM10_mean'].rank(ascending=True)) / 3
        })
        rankings = rankings.sort_values('Overall_Score')
        print(rankings)
        
        return city_stats, rankings

    def generate_summary_report(self):
        """Generate a comprehensive summary report"""
        print("\n" + "="*60)
        print("COMPREHENSIVE AIR QUALITY ANALYSIS SUMMARY")
        print("="*60)
        
        # Basic info
        self.basic_info()
        
        # AQI analysis
        print("\n" + "-"*40)
        city_aqi, monthly_aqi, seasonal_aqi = self.aqi_analysis()
        
        # Correlations
        print("\n" + "-"*40)
        correlation_matrix = self.pollutant_correlation_analysis()
        
        # Weather relationships
        print("\n" + "-"*40)
        weather_corr = self.weather_pollution_relationship()
        
        # Temporal patterns
        print("\n" + "-"*40)
        yearly_aqi, weekday_aqi, weekend_comparison = self.temporal_analysis()
        
        # Extreme events
        print("\n" + "-"*40)
        severe_days, very_poor_days, worst_days = self.extreme_pollution_events()
        
        # City comparison
        print("\n" + "-"*40)
        city_stats, rankings = self.city_comparison()
        
        # Key insights
        print("\n" + "="*60)
        print("KEY INSIGHTS")
        print("="*60)
        
        # Most polluted city
        most_polluted = city_aqi.index[0]
        least_polluted = city_aqi.index[-1]
        print(f"• Most polluted city: {most_polluted} (Avg AQI: {city_aqi.loc[most_polluted, 'mean']:.1f})")
        print(f"• Least polluted city: {least_polluted} (Avg AQI: {city_aqi.loc[least_polluted, 'mean']:.1f})")
        
        # Worst season
        worst_season = seasonal_aqi.idxmax()
        best_season = seasonal_aqi.idxmin()
        print(f"• Worst season for air quality: {worst_season} (Avg AQI: {seasonal_aqi[worst_season]:.1f})")
        print(f"• Best season for air quality: {best_season} (Avg AQI: {seasonal_aqi[best_season]:.1f})")
        
        # Worst month
        worst_month = monthly_aqi.idxmax()
        best_month = monthly_aqi.idxmin()
        month_names = {1:'Jan', 2:'Feb', 3:'Mar', 4:'Apr', 5:'May', 6:'Jun',
                      7:'Jul', 8:'Aug', 9:'Sep', 10:'Oct', 11:'Nov', 12:'Dec'}
        print(f"• Worst month: {month_names[worst_month]} (Avg AQI: {monthly_aqi[worst_month]:.1f})")
        print(f"• Best month: {month_names[best_month]} (Avg AQI: {monthly_aqi[best_month]:.1f})")
        
        # Data quality
        good_days = len(self.df[self.df['AQI_Category'] == 'Good'])
        total_days = len(self.df)
        print(f"• Good air quality days: {good_days}/{total_days} ({good_days/total_days*100:.1f}%)")
        
        return {
            'city_aqi': city_aqi,
            'monthly_aqi': monthly_aqi,
            'seasonal_aqi': seasonal_aqi,
            'correlation_matrix': correlation_matrix,
            'weather_corr': weather_corr,
            'city_stats': city_stats,
            'rankings': rankings
        }

if __name__ == "__main__":
    # Example usage
    eda = AirQualityEDA(data_path='data/indian_air_quality_data.csv')
    results = eda.generate_summary_report()