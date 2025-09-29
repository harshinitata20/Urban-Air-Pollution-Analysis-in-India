# Urban Air Pollution Analysis in India

A comprehensive data analytics project that analyzes and visualizes urban air pollution levels across major Indian cities including Delhi, Mumbai, Bangalore, Chennai, Kolkata, and Hyderabad.

## 🎯 Project Overview

This project provides in-depth analysis of air quality patterns across India's major metropolitan areas, focusing on:
- **Data Analytics**: Statistical analysis of air quality patterns
- **Visualization**: Interactive and static charts for insights
- **Health Impact**: Assessment of air quality effects on public health
- **Temporal Analysis**: Seasonal and monthly pollution trends
- **City Comparison**: Ranking and comparison across cities

## 🏙️ Cities Covered

- **Delhi** - National Capital Region
- **Mumbai** - Financial Capital
- **Bangalore** - Tech Hub
- **Chennai** - Industrial Center
- **Kolkata** - Cultural Capital
- **Hyderabad** - Cyberabad

## 📊 Key Features

### 🌟 Interactive Streamlit Dashboard
- **Real-time Data Exploration**: Filter by city, date range, season, and pollutant types
- **6 Comprehensive Tabs**: 
  - 📊 **Overview**: High-level statistics and key insights
  - 🏙️ **City Analysis**: Deep dive into individual city patterns
  - 📈 **Trends**: Temporal analysis with interactive time series
  - 🌤️ **Weather Impact**: Correlation between weather and pollution
  - 🏥 **Health Assessment**: Risk profiles and health recommendations
  - 🔍 **Data Explorer**: Raw data access with advanced filtering
- **Interactive Visualizations**: AQI gauges, trend charts, heatmaps, correlation plots
- **Health Risk Assessment**: City-wise risk profiles and actionable recommendations
- **Data Export**: Download filtered datasets in CSV format
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Live Updates**: Real-time filtering and chart updates

### Data Generation
- Realistic synthetic air quality data for 6 major cities
- Multiple pollutants: PM2.5, PM10, NO2, SO2, CO, O3
- Weather factors: Temperature, humidity, wind speed
- Indian AQI calculation standards
- Seasonal variations and city-specific patterns

### Exploratory Data Analysis
- City-wise average AQI analysis
- Seasonal patterns (Winter, Summer, Monsoon, Post-Monsoon)
- Correlation between pollutants
- Weather-pollution relationships
- Weekend vs weekday patterns
- Extreme pollution event analysis

### Comprehensive Visualizations
- **Interactive Plotly Charts**: Time series, heatmaps, scatter plots
- **Static Matplotlib Plots**: Comprehensive analysis overview
- **City Comparison**: Bar charts and rankings
- **Temporal Trends**: Monthly and seasonal patterns
- **Health Impact**: AQI category distributions

### Health Impact Assessment
- Risk categorization by city
- Health advisory recommendations
- Good vs unhealthy air quality days analysis
- Population exposure assessments

## 📁 Project Structure

```
india_air_pollution_analysis/
├── data/                           # Generated datasets
│   └── indian_air_quality_data.csv
├── notebooks/                      # Jupyter analysis notebooks
│   └── urban_air_pollution_analysis.ipynb
├── visualizations/                 # Generated charts and plots
│   ├── *.html (interactive plots)
│   └── *.png (static plots)
├── exports/                        # Analysis results and reports
│   ├── city_aqi_statistics.csv
│   ├── city_health_risk_profiles.csv
│   ├── pollutant_correlations.csv
│   └── temporal_trends.csv
├── streamlit_dashboard.py         # 🌟 Interactive Streamlit Dashboard
├── run_dashboard.bat              # Windows launcher for dashboard
├── data_generator.py              # Synthetic data generation
├── eda_analysis.py                # Exploratory data analysis
├── visualization.py               # Comprehensive visualizations
├── main_analysis.py              # Complete analysis pipeline
├── requirements.txt               # Python dependencies
└── README.md                     # This file
```

## 🚀 Getting Started

### Prerequisites

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install pandas numpy matplotlib seaborn plotly jupyter streamlit
```

### Running the Analysis

#### Option 1: Interactive Streamlit Dashboard 🌟
```bash
streamlit run streamlit_dashboard.py
```
Or simply double-click `run_dashboard.bat` on Windows

#### Option 2: Run Complete Pipeline
```bash
python main_analysis.py
```

#### Option 3: Use Jupyter Notebook
```bash
jupyter notebook notebooks/urban_air_pollution_analysis.ipynb
```

#### Option 4: Step-by-Step Analysis
```python
# Generate data
from data_generator import IndianAirQualityDataGenerator
generator = IndianAirQualityDataGenerator()
data = generator.generate_data()

# Perform EDA
from eda_analysis import AirQualityEDA
eda = AirQualityEDA(dataframe=data)
results = eda.generate_summary_report()

# Create visualizations
from visualization import AirQualityVisualizer
visualizer = AirQualityVisualizer(dataframe=data)
plots = visualizer.create_comprehensive_dashboard()
```

## 📈 Key Insights

### Air Quality Rankings (Typical Results)
1. **Chennai** - Best air quality (Coastal advantage)
2. **Bangalore** - Moderate levels (Tech city planning)
3. **Hyderabad** - Growing concerns (Rapid urbanization)
4. **Mumbai** - Industrial impact (High density)
5. **Kolkata** - Traditional pollution (Industrial legacy)
6. **Delhi** - Severe pollution (Geographic factors)

### Seasonal Patterns
- **Winter**: Highest pollution (temperature inversion)
- **Summer**: High temperatures, dust storms
- **Monsoon**: Natural cleansing effect
- **Post-Monsoon**: Transitional period

### Health Impact Findings
- **Good Air Days**: Typically 15-25% across cities
- **Unhealthy Days**: 30-60% depending on city and season
- **Severe Events**: Concentrated in winter months
- **Regional Variations**: Coastal cities perform better

## 🎯 Applications

### Policy Making
- Evidence-based environmental regulations
- Seasonal intervention strategies
- City-specific pollution control measures
- Public health advisory systems

### Urban Planning
- Air quality considerations in development
- Green space optimization
- Traffic management strategies
- Industrial zone planning

### Public Health
- Risk assessment frameworks
- Health advisory systems
- Vulnerable population protection
- Healthcare resource allocation

### Research & Development
- Air quality prediction models
- Pollution source identification
- Intervention effectiveness studies
- Climate change impact analysis

## 📊 Output Examples

### Generated Visualizations
- **AQI Trends**: Time series showing pollution evolution
- **City Comparison**: Bar charts ranking cities by air quality
- **Seasonal Heatmaps**: Month vs city pollution patterns
- **Correlation Matrices**: Pollutant relationship analysis
- **Health Impact Charts**: Risk categorization by city
- **Weather Relationships**: Scatter plots showing environmental factors

### Exported Data
- **City Statistics**: Average AQI, pollutant levels, rankings
- **Health Profiles**: Risk assessments for each city
- **Temporal Trends**: Monthly and seasonal patterns
- **Correlation Analysis**: Pollutant and weather relationships

## 🔍 Technical Details

### Data Generation Methodology
- **Realistic Baselines**: Based on actual Indian city pollution levels
- **Seasonal Modeling**: Temperature inversion, monsoon effects
- **Weather Integration**: Temperature, humidity, wind speed impacts
- **Indian AQI Standards**: Accurate calculation per government guidelines
- **City Characteristics**: Population, geography, industrial factors

### Analysis Framework
- **Statistical Methods**: Correlation analysis, trend detection
- **Visualization**: Interactive Plotly, publication-ready Matplotlib
- **Health Assessment**: Risk categorization, exposure analysis
- **Temporal Analysis**: Seasonal decomposition, pattern recognition

## 🎨 Visualization Features

### Interactive Plotly Charts
- Zoom and pan functionality
- Hover information details
- City selection/filtering
- Time range selection
- Export capabilities

### Static Matplotlib Plots
- Publication-ready quality
- Comprehensive multi-panel layouts
- Professional styling
- High-resolution outputs

## 🔧 Customization Options

### Modify Cities
```python
cities = {
    'YourCity': {
        'base_pm25': 75,  # Baseline PM2.5 level
        'base_pm10': 100, # Baseline PM10 level
        # ... other parameters
    }
}
```

### Adjust Time Periods
```python
data = generator.generate_data(
    start_date='2020-01-01', 
    end_date='2024-12-31'
)
```

### Custom Analysis
```python
# Focus on specific pollutants
pollutants = ['PM2.5', 'PM10', 'NO2']
analysis = eda.pollutant_correlation_analysis()

# Custom time periods
winter_data = df[df['Season'] == 'Winter']
summer_analysis = AirQualityEDA(dataframe=summer_data)
```

## 📋 Requirements

### Python Libraries
- `pandas >= 1.3.0` - Data manipulation and analysis
- `numpy >= 1.21.0` - Numerical computations
- `matplotlib >= 3.4.0` - Static plotting
- `seaborn >= 0.11.0` - Statistical visualizations
- `plotly >= 5.0.0` - Interactive visualizations
- `jupyter >= 1.0.0` - Notebook interface (optional)

### System Requirements
- Python 3.7+
- 4GB RAM (for large datasets)
- 1GB disk space for outputs

## 🤝 Contributing

Contributions are welcome! Areas for enhancement:
- Integration with real air quality APIs
- Advanced ML prediction models
- Real-time data processing
- Additional Indian cities
- Mobile app development
- Policy recommendation engine

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Indian pollution data patterns based on CPCB guidelines
- AQI calculation standards from Government of India
- Weather correlation models from environmental research
- City characteristics from urban planning studies

## 📞 Contact

For questions, suggestions, or collaborations:
- Create an issue in the repository
- Contribute via pull requests
- Share insights from your analysis

---

**🌱 Supporting Clean Air Initiatives Across India** 🇮🇳

This project aims to provide data-driven insights for better air quality management and public health protection across India's urban centers.