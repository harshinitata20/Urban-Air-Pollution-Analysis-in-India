"""
Urban Air Pollution Analysis in India - Streamlit Dashboard
Interactive web application for exploring air quality data across Indian cities
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.figure_factory as ff
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import os

# Import custom modules
from data_generator import IndianAirQualityDataGenerator
from eda_analysis import AirQualityEDA
from visualization import AirQualityVisualizer

# Page configuration
st.set_page_config(
    page_title="Urban Air Pollution Analysis - India",
    page_icon="🌫️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .stAlert > div {
        padding-top: 1rem;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load or generate air quality data"""
    data_file = 'data/indian_air_quality_data.csv'
    
    if os.path.exists(data_file):
        df = pd.read_csv(data_file)
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    else:
        # Generate new data
        generator = IndianAirQualityDataGenerator()
        df = generator.generate_data(start_date='2022-01-01', end_date='2024-12-31')
        
        # Create data directory if it doesn't exist
        if not os.path.exists('data'):
            os.makedirs('data')
        
        generator.save_data(df)
        return df

@st.cache_data
def get_city_stats(df):
    """Calculate city-wise statistics"""
    city_stats = df.groupby('City').agg({
        'AQI': ['mean', 'median', 'std', 'min', 'max'],
        'PM2.5': 'mean',
        'PM10': 'mean',
        'NO2': 'mean',
        'SO2': 'mean',
        'CO': 'mean',
        'O3': 'mean'
    }).round(2)
    
    # Flatten column names
    city_stats.columns = [f"{col[0]}_{col[1]}" if col[1] != '' else col[0] for col in city_stats.columns]
    return city_stats.sort_values('AQI_mean', ascending=False)

@st.cache_data
def get_temporal_stats(df):
    """Calculate temporal statistics"""
    monthly_aqi = df.groupby('Month')['AQI'].mean().round(2)
    seasonal_aqi = df.groupby('Season')['AQI'].mean().round(2)
    yearly_aqi = df.groupby(['Year', 'City'])['AQI'].mean().unstack().round(2)
    return monthly_aqi, seasonal_aqi, yearly_aqi

def create_aqi_gauge(aqi_value, title="Air Quality Index"):
    """Create AQI gauge chart"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = aqi_value,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': title, 'font': {'size': 20}},
        delta = {'reference': 100},
        gauge = {
            'axis': {'range': [None, 500]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgreen"},
                {'range': [50, 100], 'color': "yellow"},
                {'range': [100, 200], 'color': "orange"},
                {'range': [200, 300], 'color': "red"},
                {'range': [300, 400], 'color': "purple"},
                {'range': [400, 500], 'color': "maroon"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 300
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig

def main():
    """Main dashboard function"""
    
    # Header
    st.markdown('<div class="main-header">🌫️ Urban Air Pollution Analysis in India 🇮🇳</div>', 
                unsafe_allow_html=True)
    
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <p style="font-size: 1.2rem; color: #666;">
            Comprehensive analysis of air quality patterns across major Indian cities
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    with st.spinner('Loading air quality data...'):
        df = load_data()
    
    # Sidebar
    st.sidebar.header("🎛️ Dashboard Controls")
    
    # City selection
    cities = ['All Cities'] + list(df['City'].unique())
    selected_city = st.sidebar.selectbox("Select City", cities)
    
    # Date range
    min_date = df['Date'].min()
    max_date = df['Date'].max()
    
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    # Filter data
    if len(date_range) == 2:
        start_date, end_date = date_range
        filtered_df = df[(df['Date'] >= pd.to_datetime(start_date)) & 
                        (df['Date'] <= pd.to_datetime(end_date))]
    else:
        filtered_df = df
    
    if selected_city != 'All Cities':
        filtered_df = filtered_df[filtered_df['City'] == selected_city]
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📊 Overview", "🏙️ City Analysis", "📈 Trends", "🌡️ Weather Impact", 
        "⚠️ Health Assessment", "📋 Data Explorer"
    ])
    
    with tab1:
        st.header("📊 Air Quality Overview")
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            avg_aqi = filtered_df['AQI'].mean()
            st.metric(
                label="Average AQI", 
                value=f"{avg_aqi:.1f}",
                delta=f"{avg_aqi - 100:.1f} from Satisfactory"
            )
        
        with col2:
            good_days = len(filtered_df[filtered_df['AQI_Category'] == 'Good'])
            total_days = len(filtered_df)
            good_pct = (good_days / total_days) * 100 if total_days > 0 else 0
            st.metric(
                label="Good Air Days", 
                value=f"{good_pct:.1f}%",
                delta=f"{good_days} days"
            )
        
        with col3:
            unhealthy_days = len(filtered_df[filtered_df['AQI'] >= 200])
            unhealthy_pct = (unhealthy_days / total_days) * 100 if total_days > 0 else 0
            st.metric(
                label="Unhealthy Days", 
                value=f"{unhealthy_pct:.1f}%",
                delta=f"{unhealthy_days} days"
            )
        
        with col4:
            max_aqi = filtered_df['AQI'].max()
            worst_date = filtered_df[filtered_df['AQI'] == max_aqi]['Date'].iloc[0]
            st.metric(
                label="Worst AQI", 
                value=f"{max_aqi}",
                delta=f"{worst_date.strftime('%Y-%m-%d')}"
            )
        
        # AQI Gauge and Distribution
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Current AQI Status")
            gauge_fig = create_aqi_gauge(avg_aqi, f"Average AQI: {selected_city}")
            st.plotly_chart(gauge_fig, use_container_width=True)
        
        with col2:
            st.subheader("AQI Category Distribution")
            aqi_dist = filtered_df['AQI_Category'].value_counts()
            
            colors = {
                'Good': '#00E400',
                'Satisfactory': '#FFFF00', 
                'Moderate': '#FF7E00',
                'Poor': '#FF0000',
                'Very Poor': '#8F3F97',
                'Severe': '#7E0023'
            }
            
            pie_colors = [colors.get(cat, '#000000') for cat in aqi_dist.index]
            
            fig_pie = px.pie(
                values=aqi_dist.values,
                names=aqi_dist.index,
                title="AQI Categories",
                color_discrete_sequence=pie_colors
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        # Monthly trends
        st.subheader("📅 Monthly AQI Trends")
        monthly_data = filtered_df.groupby(filtered_df['Date'].dt.to_period('M'))['AQI'].mean().reset_index()
        monthly_data['Date'] = monthly_data['Date'].dt.to_timestamp()
        
        fig_monthly = px.line(
            monthly_data, 
            x='Date', 
            y='AQI',
            title='Monthly Average AQI Trend',
            markers=True
        )
        fig_monthly.add_hline(y=100, line_dash="dash", line_color="orange", 
                             annotation_text="Satisfactory Threshold")
        fig_monthly.add_hline(y=200, line_dash="dash", line_color="red", 
                             annotation_text="Poor Threshold")
        
        st.plotly_chart(fig_monthly, use_container_width=True)
    
    with tab2:
        st.header("🏙️ City-wise Air Quality Analysis")
        
        if selected_city == 'All Cities':
            # City comparison
            city_stats = get_city_stats(filtered_df)
            
            # City ranking bar chart
            st.subheader("🏆 City Rankings by Average AQI")
            
            city_aqi = filtered_df.groupby('City')['AQI'].mean().sort_values(ascending=True)
            
            fig_cities = px.bar(
                x=city_aqi.values,
                y=city_aqi.index,
                orientation='h',
                title="Average AQI by City",
                labels={'x': 'Average AQI', 'y': 'City'},
                color=city_aqi.values,
                color_continuous_scale='RdYlGn_r'
            )
            st.plotly_chart(fig_cities, use_container_width=True)
            
            # City statistics table
            st.subheader("📊 Detailed City Statistics")
            st.dataframe(city_stats, use_container_width=True)
            
            # Pollutant comparison
            st.subheader("💨 Pollutant Levels by City")
            
            pollutants = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3']
            city_pollutants = filtered_df.groupby('City')[pollutants].mean()
            
            fig_pollutants = go.Figure()
            
            for pollutant in pollutants:
                fig_pollutants.add_trace(go.Bar(
                    name=pollutant,
                    x=city_pollutants.index,
                    y=city_pollutants[pollutant],
                    text=city_pollutants[pollutant].round(1),
                    textposition='auto'
                ))
            
            fig_pollutants.update_layout(
                title="Average Pollutant Concentrations by City",
                xaxis_title="City",
                yaxis_title="Concentration (μg/m³)",
                barmode='group'
            )
            
            st.plotly_chart(fig_pollutants, use_container_width=True)
            
        else:
            # Single city analysis
            city_data = filtered_df[filtered_df['City'] == selected_city]
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                avg_aqi = city_data['AQI'].mean()
                st.metric("Average AQI", f"{avg_aqi:.1f}")
            
            with col2:
                good_days = len(city_data[city_data['AQI_Category'] == 'Good'])
                total_days = len(city_data)
                good_pct = (good_days / total_days) * 100
                st.metric("Good Air Days", f"{good_pct:.1f}%")
            
            with col3:
                worst_aqi = city_data['AQI'].max()
                st.metric("Worst AQI", f"{worst_aqi}")
            
            # City-specific trends
            st.subheader(f"📈 {selected_city} AQI Trends")
            
            city_monthly = city_data.groupby(city_data['Date'].dt.to_period('M'))['AQI'].mean().reset_index()
            city_monthly['Date'] = city_monthly['Date'].dt.to_timestamp()
            
            fig_city_trend = px.line(
                city_monthly,
                x='Date',
                y='AQI',
                title=f'{selected_city} Monthly AQI Trend',
                markers=True
            )
            
            st.plotly_chart(fig_city_trend, use_container_width=True)
    
    with tab3:
        st.header("📈 Temporal Trends Analysis")
        
        # Seasonal patterns
        st.subheader("🌍 Seasonal Patterns")
        
        seasonal_data = filtered_df.groupby('Season')['AQI'].mean().sort_values(ascending=False)
        
        fig_seasonal = px.bar(
            x=seasonal_data.index,
            y=seasonal_data.values,
            title="Average AQI by Season",
            labels={'x': 'Season', 'y': 'Average AQI'},
            color=seasonal_data.values,
            color_continuous_scale='RdYlGn_r'
        )
        
        st.plotly_chart(fig_seasonal, use_container_width=True)
        
        # Monthly heatmap
        st.subheader("🗓️ Monthly Pollution Patterns")
        
        if selected_city == 'All Cities':
            monthly_heatmap_data = filtered_df.groupby(['City', 'Month'])['AQI'].mean().unstack()
        else:
            monthly_heatmap_data = filtered_df.groupby(['Year', 'Month'])['AQI'].mean().unstack()
        
        fig_heatmap = px.imshow(
            monthly_heatmap_data.values,
            x=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
               'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
            y=monthly_heatmap_data.index,
            color_continuous_scale='RdYlGn_r',
            title="Average AQI Heatmap: Month vs City" if selected_city == 'All Cities' else f"{selected_city} - Year vs Month AQI"
        )
        
        st.plotly_chart(fig_heatmap, use_container_width=True)
        
        # Weekday patterns
        st.subheader("📅 Weekday vs Weekend Patterns")
        
        weekday_data = filtered_df.groupby(['Weekday', 'Is_Weekend'])['AQI'].mean().unstack()
        weekday_data.columns = ['Weekday', 'Weekend']
        
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        weekday_data = weekday_data.reindex(day_order)
        
        fig_weekday = go.Figure()
        fig_weekday.add_trace(go.Bar(name='Weekday', x=weekday_data.index[:5], y=weekday_data['Weekday'][:5]))
        fig_weekday.add_trace(go.Bar(name='Weekend', x=weekday_data.index[5:], y=weekday_data['Weekend'][5:]))
        
        fig_weekday.update_layout(
            title="Average AQI: Weekdays vs Weekends",
            xaxis_title="Day of Week",
            yaxis_title="Average AQI",
            barmode='group'
        )
        
        st.plotly_chart(fig_weekday, use_container_width=True)
    
    with tab4:
        st.header("🌡️ Weather Impact on Air Quality")
        
        # Weather correlations
        weather_vars = ['Temperature', 'Humidity', 'Wind_Speed']
        correlations = filtered_df[weather_vars + ['AQI']].corr()['AQI'][:-1]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔗 Weather-AQI Correlations")
            
            fig_corr = px.bar(
                x=correlations.index,
                y=correlations.values,
                title="Correlation between Weather and AQI",
                labels={'x': 'Weather Parameter', 'y': 'Correlation with AQI'},
                color=correlations.values,
                color_continuous_scale='RdBu_r'
            )
            
            st.plotly_chart(fig_corr, use_container_width=True)
        
        with col2:
            st.subheader("📊 Correlation Values")
            for var, corr in correlations.items():
                direction = "📈 Positive" if corr > 0 else "📉 Negative"
                strength = "Strong" if abs(corr) > 0.5 else "Moderate" if abs(corr) > 0.3 else "Weak"
                st.metric(var, f"{corr:.3f}", delta=f"{direction}, {strength}")
        
        # Scatter plots
        st.subheader("🌤️ Weather vs Pollution Relationships")
        
        fig_weather = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Temperature vs AQI', 'Humidity vs AQI', 
                          'Wind Speed vs AQI', 'Temperature vs PM2.5'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        # Temperature vs AQI
        fig_weather.add_trace(
            go.Scatter(x=filtered_df['Temperature'], y=filtered_df['AQI'], 
                      mode='markers', name='Temp vs AQI', opacity=0.6),
            row=1, col=1
        )
        
        # Humidity vs AQI
        fig_weather.add_trace(
            go.Scatter(x=filtered_df['Humidity'], y=filtered_df['AQI'],
                      mode='markers', name='Humidity vs AQI', opacity=0.6),
            row=1, col=2
        )
        
        # Wind Speed vs AQI
        fig_weather.add_trace(
            go.Scatter(x=filtered_df['Wind_Speed'], y=filtered_df['AQI'],
                      mode='markers', name='Wind vs AQI', opacity=0.6),
            row=2, col=1
        )
        
        # Temperature vs PM2.5
        fig_weather.add_trace(
            go.Scatter(x=filtered_df['Temperature'], y=filtered_df['PM2.5'],
                      mode='markers', name='Temp vs PM2.5', opacity=0.6),
            row=2, col=2
        )
        
        fig_weather.update_layout(
            title_text="Weather vs Pollution Relationships",
            showlegend=False,
            height=600
        )
        
        st.plotly_chart(fig_weather, use_container_width=True)
    
    with tab5:
        st.header("⚠️ Health Impact Assessment")
        
        # Health risk categories
        st.subheader("🏥 Health Risk by AQI Categories")
        
        health_impact = {
            'Good (0-50)': 'Minimal impact - Air quality is satisfactory',
            'Satisfactory (51-100)': 'Minor breathing discomfort to sensitive people',
            'Moderate (101-200)': 'Breathing discomfort to most people on prolonged exposure',
            'Poor (201-300)': 'Breathing discomfort to most people on prolonged exposure',
            'Very Poor (301-400)': 'Respiratory illness on prolonged exposure',
            'Severe (401-500)': 'Affects healthy people and seriously impacts those with existing diseases'
        }
        
        aqi_counts = filtered_df['AQI_Category'].value_counts()
        total_records = len(filtered_df)
        
        for category, impact in health_impact.items():
            category_name = category.split(' ')[0]
            if category_name in aqi_counts.index:
                count = aqi_counts[category_name]
                percentage = (count / total_records) * 100
                
                if category_name == 'Good':
                    st.success(f"🟢 **{category}**: {count:,} days ({percentage:.1f}%) - {impact}")
                elif category_name == 'Satisfactory':
                    st.info(f"🟡 **{category}**: {count:,} days ({percentage:.1f}%) - {impact}")
                elif category_name in ['Moderate']:
                    st.warning(f"🟠 **{category}**: {count:,} days ({percentage:.1f}%) - {impact}")
                else:
                    st.error(f"🔴 **{category}**: {count:,} days ({percentage:.1f}%) - {impact}")
        
        # City health risk profiles
        st.subheader("🏙️ City Health Risk Profiles")
        
        if selected_city == 'All Cities':
            city_health = []
            
            for city in filtered_df['City'].unique():
                city_data = filtered_df[filtered_df['City'] == city]
                total_days = len(city_data)
                
                good_days = len(city_data[city_data['AQI_Category'] == 'Good'])
                unhealthy_days = len(city_data[city_data['AQI_Category'].isin(['Poor', 'Very Poor', 'Severe'])])
                avg_aqi = city_data['AQI'].mean()
                
                good_pct = (good_days / total_days) * 100
                unhealthy_pct = (unhealthy_days / total_days) * 100
                
                if unhealthy_pct < 10:
                    risk_category = "Low Risk 🟢"
                elif unhealthy_pct < 25:
                    risk_category = "Moderate Risk 🟡"
                elif unhealthy_pct < 50:
                    risk_category = "High Risk 🟠"
                else:
                    risk_category = "Very High Risk 🔴"
                
                city_health.append({
                    'City': city,
                    'Average AQI': f"{avg_aqi:.1f}",
                    'Good Days (%)': f"{good_pct:.1f}%",
                    'Unhealthy Days (%)': f"{unhealthy_pct:.1f}%",
                    'Risk Category': risk_category
                })
            
            health_df = pd.DataFrame(city_health)
            st.dataframe(health_df, use_container_width=True)
        
        # Extreme pollution events
        st.subheader("🚨 Extreme Pollution Events")
        
        severe_days = filtered_df[filtered_df['AQI'] >= 300]
        very_severe_days = filtered_df[filtered_df['AQI'] >= 400]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric(
                "Poor+ Days (AQI ≥ 300)", 
                f"{len(severe_days):,}",
                delta=f"{len(severe_days)/len(filtered_df)*100:.1f}% of total days"
            )
        
        with col2:
            st.metric(
                "Severe Days (AQI ≥ 400)", 
                f"{len(very_severe_days):,}",
                delta=f"{len(very_severe_days)/len(filtered_df)*100:.1f}% of total days"
            )
        
        if len(severe_days) > 0:
            st.subheader("🔥 Top 10 Most Polluted Days")
            worst_days = severe_days.nlargest(10, 'AQI')[['Date', 'City', 'AQI', 'PM2.5', 'PM10', 'Season']]
            st.dataframe(worst_days, use_container_width=True)
    
    with tab6:
        st.header("📋 Data Explorer")
        
        # Data filters
        col1, col2, col3 = st.columns(3)
        
        with col1:
            season_filter = st.selectbox("Season", ['All'] + list(filtered_df['Season'].unique()))
        
        with col2:
            aqi_category_filter = st.selectbox("AQI Category", ['All'] + list(filtered_df['AQI_Category'].unique()))
        
        with col3:
            year_filter = st.selectbox("Year", ['All'] + list(filtered_df['Year'].unique()))
        
        # Apply additional filters
        explorer_df = filtered_df.copy()
        
        if season_filter != 'All':
            explorer_df = explorer_df[explorer_df['Season'] == season_filter]
        
        if aqi_category_filter != 'All':
            explorer_df = explorer_df[explorer_df['AQI_Category'] == aqi_category_filter]
        
        if year_filter != 'All':
            explorer_df = explorer_df[explorer_df['Year'] == year_filter]
        
        # Display filtered data
        st.subheader(f"📊 Filtered Data ({len(explorer_df):,} records)")
        
        # Summary statistics
        st.write("**Summary Statistics:**")
        numeric_columns = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'AQI', 'Temperature', 'Humidity', 'Wind_Speed']
        st.dataframe(explorer_df[numeric_columns].describe(), use_container_width=True)
        
        # Raw data
        st.subheader("🗃️ Raw Data")
        st.dataframe(explorer_df, use_container_width=True)
        
        # Download data
        csv = explorer_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data as CSV",
            data=csv,
            file_name=f'air_quality_data_{selected_city}_{datetime.now().strftime("%Y%m%d")}.csv',
            mime='text/csv',
        )
    
    # Footer
    st.markdown("---")
    min_date = df['Date'].min()
    max_date = df['Date'].max()
    st.markdown(f"""
    <div style="text-align: center; color: #666; margin-top: 2rem;">
        <p>🌱 <strong>Urban Air Pollution Analysis Dashboard</strong> 🇮🇳</p>
        <p>Data-driven insights for cleaner air and healthier cities</p>
        <p style="font-size: 0.9rem;">
            Cities: Delhi | Mumbai | Bangalore | Chennai | Kolkata | Hyderabad<br>
            Data Period: {min_date.strftime('%Y-%m-%d')} to {max_date.strftime('%Y-%m-%d')} | Total Records: {len(df):,}
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()