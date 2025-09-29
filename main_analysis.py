"""
Urban Air Pollution Analysis in India - Main Analysis Runner
Orchestrates the entire analysis pipeline
"""

from data_generator import IndianAirQualityDataGenerator
from eda_analysis import AirQualityEDA
from visualization import AirQualityVisualizer
import pandas as pd
import os

def main():
    """Main function to run the complete analysis"""
    
    print("🌟 Urban Air Pollution Analysis in India 🌟")
    print("=" * 50)
    
    # Create data directory if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
    
    if not os.path.exists('visualizations'):
        os.makedirs('visualizations')
    
    # Step 1: Generate synthetic data
    print("\n📊 Step 1: Generating Synthetic Air Quality Data...")
    generator = IndianAirQualityDataGenerator()
    
    # Check if data file already exists
    data_file = 'data/indian_air_quality_data.csv'
    if os.path.exists(data_file):
        print(f"✅ Data file already exists at {data_file}")
        print("Loading existing data...")
        data = pd.read_csv(data_file)
        data['Date'] = pd.to_datetime(data['Date'])
    else:
        print("Generating new synthetic data...")
        data = generator.generate_data(start_date='2022-01-01', end_date='2024-12-31')
        generator.save_data(data)
    
    print(f"✅ Data loaded: {len(data)} records for {data['City'].nunique()} cities")
    
    # Step 2: Perform EDA
    print("\n🔍 Step 2: Performing Exploratory Data Analysis...")
    eda = AirQualityEDA(dataframe=data)
    analysis_results = eda.generate_summary_report()
    print("✅ EDA completed")
    
    # Step 3: Create visualizations
    print("\n📈 Step 3: Creating Visualizations...")
    visualizer = AirQualityVisualizer(dataframe=data)
    
    # Create interactive plots
    print("Creating interactive Plotly visualizations...")
    interactive_plots = visualizer.create_comprehensive_dashboard(save_path='visualizations')
    
    # Create static matplotlib plots
    print("Creating static matplotlib plots...")
    matplotlib_fig = visualizer.create_matplotlib_plots(save_path='visualizations')
    
    print("✅ All visualizations created and saved")
    
    # Step 4: Generate summary insights
    print("\n💡 Step 4: Key Insights Summary")
    print("=" * 40)
    
    # Top insights
    city_rankings = analysis_results['city_aqi'].sort_values('mean', ascending=False)
    monthly_patterns = analysis_results['monthly_aqi']
    seasonal_patterns = analysis_results['seasonal_aqi']
    
    print(f"🏙️  Most Polluted City: {city_rankings.index[0]} (Avg AQI: {city_rankings.iloc[0]['mean']:.1f})")
    print(f"🌿 Cleanest City: {city_rankings.index[-1]} (Avg AQI: {city_rankings.iloc[-1]['mean']:.1f})")
    print(f"❄️  Worst Season: {seasonal_patterns.idxmax()} (Avg AQI: {seasonal_patterns.max():.1f})")
    print(f"🌱 Best Season: {seasonal_patterns.idxmin()} (Avg AQI: {seasonal_patterns.min():.1f})")
    
    # Month insights
    worst_month = monthly_patterns.idxmax()
    best_month = monthly_patterns.idxmin()
    month_names = {1:'January', 2:'February', 3:'March', 4:'April', 5:'May', 6:'June',
                   7:'July', 8:'August', 9:'September', 10:'October', 11:'November', 12:'December'}
    print(f"📅 Worst Month: {month_names[worst_month]} (Avg AQI: {monthly_patterns[worst_month]:.1f})")
    print(f"📅 Best Month: {month_names[best_month]} (Avg AQI: {monthly_patterns[best_month]:.1f})")
    
    # Data quality insights
    aqi_category_dist = data['AQI_Category'].value_counts()
    good_days_pct = (aqi_category_dist.get('Good', 0) / len(data)) * 100
    poor_plus_days_pct = ((aqi_category_dist.get('Poor', 0) + 
                          aqi_category_dist.get('Very Poor', 0) + 
                          aqi_category_dist.get('Severe', 0)) / len(data)) * 100
    
    print(f"✅ Good Air Quality Days: {good_days_pct:.1f}%")
    print(f"⚠️  Poor+ Air Quality Days: {poor_plus_days_pct:.1f}%")
    
    print("\n📁 Output Files Generated:")
    print("=" * 30)
    print("📊 Data: data/indian_air_quality_data.csv")
    print("📈 Interactive Visualizations: visualizations/*.html")
    print("📊 Static Plot: visualizations/comprehensive_analysis.png")
    
    print("\n🎉 Analysis Complete! Check the visualizations folder for all charts.")
    
    return data, analysis_results, interactive_plots

def quick_insights(data_path='data/indian_air_quality_data.csv'):
    """Generate quick insights from existing data"""
    if not os.path.exists(data_path):
        print(f"❌ Data file not found at {data_path}")
        print("Run main() first to generate data")
        return
    
    data = pd.read_csv(data_path)
    data['Date'] = pd.to_datetime(data['Date'])
    
    print("🚀 Quick Insights - Urban Air Pollution in India")
    print("=" * 50)
    
    # Basic stats
    print(f"📊 Dataset: {len(data):,} records from {data['Date'].min():%Y-%m-%d} to {data['Date'].max():%Y-%m-%d}")
    print(f"🏙️  Cities: {', '.join(sorted(data['City'].unique()))}")
    
    # City rankings
    city_aqi = data.groupby('City')['AQI'].mean().sort_values(ascending=False)
    print(f"\n🏆 City Rankings (by Average AQI):")
    for i, (city, aqi) in enumerate(city_aqi.items(), 1):
        status = "🔴" if aqi > 150 else "🟡" if aqi > 100 else "🟢"
        print(f"  {i}. {city}: {aqi:.1f} {status}")
    
    # Seasonal insights
    seasonal_aqi = data.groupby('Season')['AQI'].mean()
    print(f"\n🌍 Seasonal Patterns:")
    for season, aqi in seasonal_aqi.items():
        status = "🔴" if aqi > 150 else "🟡" if aqi > 100 else "🟢"
        print(f"  {season}: {aqi:.1f} {status}")
    
    # Extreme pollution events
    severe_days = len(data[data['AQI'] >= 300])
    very_poor_days = len(data[data['AQI'] >= 200])
    print(f"\n⚠️  Extreme Pollution Events:")
    print(f"  Severe Days (AQI ≥ 300): {severe_days} ({severe_days/len(data)*100:.1f}%)")
    print(f"  Very Poor+ Days (AQI ≥ 200): {very_poor_days} ({very_poor_days/len(data)*100:.1f}%)")
    
    return data

if __name__ == "__main__":
    # Run complete analysis
    data, results, plots = main()
    
    # Also show quick insights
    print("\n" + "="*60)
    quick_insights()