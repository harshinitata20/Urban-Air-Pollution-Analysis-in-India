"""
Urban Air Pollution Analysis in India - Visualization Module
Creates comprehensive visualizations for air quality analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.figure_factory as ff
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class AirQualityVisualizer:
    def __init__(self, data_path=None, dataframe=None):
        """Initialize visualizer with data"""
        if dataframe is not None:
            self.df = dataframe.copy()
        elif data_path:
            self.df = pd.read_csv(data_path)
            self.df['Date'] = pd.to_datetime(self.df['Date'])
        else:
            raise ValueError("Either data_path or dataframe must be provided")
        
        # Set color palette
        self.city_colors = {
            'Delhi': '#FF6B6B',
            'Mumbai': '#4ECDC4', 
            'Bangalore': '#45B7D1',
            'Chennai': '#96CEB4',
            'Kolkata': '#FECA57',
            'Hyderabad': '#FF9FF3'
        }
        
        self.aqi_colors = {
            'Good': '#00E400',
            'Satisfactory': '#FFFF00',
            'Moderate': '#FF7E00',
            'Poor': '#FF0000',
            'Very Poor': '#8F3F97',
            'Severe': '#7E0023'
        }

    def plot_aqi_trends(self, save_path=None):
        """Plot AQI trends over time for all cities"""
        fig = go.Figure()
        
        for city in self.df['City'].unique():
            city_data = self.df[self.df['City'] == city].sort_values('Date')
            monthly_data = city_data.groupby(city_data['Date'].dt.to_period('M'))['AQI'].mean().reset_index()
            monthly_data['Date'] = monthly_data['Date'].dt.to_timestamp()
            
            fig.add_trace(go.Scatter(
                x=monthly_data['Date'],
                y=monthly_data['AQI'],
                mode='lines+markers',
                name=city,
                line=dict(color=self.city_colors.get(city, '#000000'), width=2),
                marker=dict(size=6)
            ))
        
        fig.update_layout(
            title='AQI Trends Over Time by City',
            xaxis_title='Date',
            yaxis_title='Average AQI',
            hovermode='x unified',
            width=1000,
            height=600,
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/aqi_trends.html")
        fig.show()
        return fig

    def plot_city_comparison_bar(self, save_path=None):
        """Bar chart comparing average AQI by city"""
        city_aqi = self.df.groupby('City')['AQI'].mean().sort_values(ascending=False)
        
        fig = go.Figure(data=[
            go.Bar(
                x=city_aqi.index,
                y=city_aqi.values,
                marker_color=[self.city_colors.get(city, '#000000') for city in city_aqi.index],
                text=[f'{val:.1f}' for val in city_aqi.values],
                textposition='auto',
            )
        ])
        
        fig.update_layout(
            title='Average AQI by City',
            xaxis_title='City',
            yaxis_title='Average AQI',
            width=800,
            height=500,
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/city_aqi_comparison.html")
        fig.show()
        return fig

    def plot_seasonal_heatmap(self, save_path=None):
        """Heatmap showing pollution levels by city and month"""
        # Create pivot table
        monthly_data = self.df.groupby(['City', 'Month'])['AQI'].mean().unstack()
        
        fig = go.Figure(data=go.Heatmap(
            z=monthly_data.values,
            x=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
               'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
            y=monthly_data.index,
            colorscale='RdYlBu_r',
            text=np.round(monthly_data.values, 1),
            texttemplate="%{text}",
            textfont={"size": 10},
            hoverongaps=False
        ))
        
        fig.update_layout(
            title='Average AQI Heatmap: City vs Month',
            xaxis_title='Month',
            yaxis_title='City',
            width=900,
            height=500,
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/seasonal_heatmap.html")
        fig.show()
        return fig

    def plot_pollutant_correlation(self, save_path=None):
        """Correlation heatmap of pollutants"""
        pollutants = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3']
        correlation_matrix = self.df[pollutants].corr()
        
        fig = go.Figure(data=go.Heatmap(
            z=correlation_matrix.values,
            x=pollutants,
            y=pollutants,
            colorscale='RdBu_r',
            zmid=0,
            text=np.round(correlation_matrix.values, 2),
            texttemplate="%{text}",
            textfont={"size": 12},
            hoverongaps=False
        ))
        
        fig.update_layout(
            title='Pollutant Correlation Matrix',
            width=700,
            height=600,
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/pollutant_correlation.html")
        fig.show()
        return fig

    def plot_aqi_distribution(self, save_path=None):
        """Distribution of AQI categories"""
        aqi_counts = self.df['AQI_Category'].value_counts()
        
        # Order categories properly
        category_order = ['Good', 'Satisfactory', 'Moderate', 'Poor', 'Very Poor', 'Severe']
        aqi_counts = aqi_counts.reindex(category_order).fillna(0)
        
        fig = go.Figure(data=[
            go.Bar(
                x=aqi_counts.index,
                y=aqi_counts.values,
                marker_color=[self.aqi_colors.get(cat, '#000000') for cat in aqi_counts.index],
                text=aqi_counts.values,
                textposition='auto',
            )
        ])
        
        fig.update_layout(
            title='Distribution of AQI Categories',
            xaxis_title='AQI Category',
            yaxis_title='Number of Days',
            width=800,
            height=500,
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/aqi_distribution.html")
        fig.show()
        return fig

    def plot_weather_pollution_scatter(self, save_path=None):
        """Scatter plots showing weather vs pollution relationships"""
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Temperature vs AQI', 'Humidity vs AQI', 
                          'Wind Speed vs AQI', 'Temperature vs PM2.5'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        # Temperature vs AQI
        fig.add_trace(
            go.Scatter(x=self.df['Temperature'], y=self.df['AQI'], 
                      mode='markers', name='Temp vs AQI',
                      marker=dict(color='red', opacity=0.6, size=4)),
            row=1, col=1
        )
        
        # Humidity vs AQI
        fig.add_trace(
            go.Scatter(x=self.df['Humidity'], y=self.df['AQI'],
                      mode='markers', name='Humidity vs AQI',
                      marker=dict(color='blue', opacity=0.6, size=4)),
            row=1, col=2
        )
        
        # Wind Speed vs AQI
        fig.add_trace(
            go.Scatter(x=self.df['Wind_Speed'], y=self.df['AQI'],
                      mode='markers', name='Wind vs AQI',
                      marker=dict(color='green', opacity=0.6, size=4)),
            row=2, col=1
        )
        
        # Temperature vs PM2.5
        fig.add_trace(
            go.Scatter(x=self.df['Temperature'], y=self.df['PM2.5'],
                      mode='markers', name='Temp vs PM2.5',
                      marker=dict(color='orange', opacity=0.6, size=4)),
            row=2, col=2
        )
        
        fig.update_layout(
            title='Weather vs Pollution Relationships',
            showlegend=False,
            width=1000,
            height=800,
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/weather_pollution_scatter.html")
        fig.show()
        return fig

    def plot_top_polluted_days(self, top_n=20, save_path=None):
        """Bar chart of top polluted days"""
        top_days = self.df.nlargest(top_n, 'AQI')
        top_days['Date_City'] = top_days['Date'].dt.strftime('%Y-%m-%d') + ' (' + top_days['City'] + ')'
        
        fig = go.Figure(data=[
            go.Bar(
                x=top_days['AQI'],
                y=top_days['Date_City'],
                orientation='h',
                marker_color='red',
                text=top_days['AQI'].round(0),
                textposition='auto',
            )
        ])
        
        fig.update_layout(
            title=f'Top {top_n} Most Polluted Days',
            xaxis_title='AQI',
            yaxis_title='Date (City)',
            width=900,
            height=max(600, top_n * 25),
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/top_polluted_days.html")
        fig.show()
        return fig

    def plot_weekday_patterns(self, save_path=None):
        """Analyze weekday vs weekend patterns"""
        day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        weekday_aqi = self.df.groupby('Weekday')['AQI'].mean().reindex(day_order)
        
        colors = ['#1f77b4'] * 5 + ['#ff7f0e', '#ff7f0e']  # Different colors for weekends
        
        fig = go.Figure(data=[
            go.Bar(
                x=weekday_aqi.index,
                y=weekday_aqi.values,
                marker_color=colors,
                text=[f'{val:.1f}' for val in weekday_aqi.values],
                textposition='auto',
            )
        ])
        
        fig.update_layout(
            title='Average AQI by Day of Week',
            xaxis_title='Day of Week',
            yaxis_title='Average AQI',
            width=800,
            height=500,
            template='plotly_white'
        )
        
        if save_path:
            fig.write_html(f"{save_path}/weekday_patterns.html")
        fig.show()
        return fig

    def create_comprehensive_dashboard(self, save_path='visualizations'):
        """Create all visualizations and save them"""
        print("Creating comprehensive visualization dashboard...")
        
        # Create all plots
        plots = {
            'aqi_trends': self.plot_aqi_trends(save_path),
            'city_comparison': self.plot_city_comparison_bar(save_path),
            'seasonal_heatmap': self.plot_seasonal_heatmap(save_path),
            'pollutant_correlation': self.plot_pollutant_correlation(save_path),
            'aqi_distribution': self.plot_aqi_distribution(save_path),
            'weather_pollution': self.plot_weather_pollution_scatter(save_path),
            'top_polluted_days': self.plot_top_polluted_days(save_path=save_path),
            'weekday_patterns': self.plot_weekday_patterns(save_path)
        }
        
        print(f"All visualizations saved to {save_path}/ directory")
        return plots

    def create_matplotlib_plots(self, save_path='visualizations'):
        """Create additional matplotlib plots for static reports"""
        plt.style.use('seaborn-v0_8')
        
        # Set up figure with subplots
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Urban Air Pollution Analysis - India', fontsize=16, fontweight='bold')
        
        # 1. City-wise Average AQI
        city_aqi = self.df.groupby('City')['AQI'].mean().sort_values(ascending=False)
        city_aqi.plot(kind='bar', ax=axes[0,0], color=['red' if x > 100 else 'orange' if x > 50 else 'green' for x in city_aqi.values])
        axes[0,0].set_title('Average AQI by City')
        axes[0,0].set_ylabel('AQI')
        axes[0,0].tick_params(axis='x', rotation=45)
        
        # 2. Monthly AQI Trends
        monthly_aqi = self.df.groupby('Month')['AQI'].mean()
        axes[0,1].plot(monthly_aqi.index, monthly_aqi.values, marker='o', linewidth=2, markersize=6)
        axes[0,1].set_title('Monthly AQI Trends')
        axes[0,1].set_xlabel('Month')
        axes[0,1].set_ylabel('Average AQI')
        axes[0,1].grid(True, alpha=0.3)
        
        # 3. AQI Category Distribution
        aqi_dist = self.df['AQI_Category'].value_counts()
        axes[0,2].pie(aqi_dist.values, labels=aqi_dist.index, autopct='%1.1f%%')
        axes[0,2].set_title('AQI Category Distribution')
        
        # 4. PM2.5 vs PM10 Scatter
        scatter_colors = [self.city_colors.get(city, '#000000') for city in self.df['City']]
        axes[1,0].scatter(self.df['PM2.5'], self.df['PM10'], c=scatter_colors, alpha=0.6, s=20)
        axes[1,0].set_title('PM2.5 vs PM10 Relationship')
        axes[1,0].set_xlabel('PM2.5 (μg/m³)')
        axes[1,0].set_ylabel('PM10 (μg/m³)')
        axes[1,0].grid(True, alpha=0.3)
        
        # 5. Seasonal Patterns
        seasonal_aqi = self.df.groupby('Season')['AQI'].mean()
        seasonal_aqi.plot(kind='bar', ax=axes[1,1], color=['skyblue', 'orange', 'green', 'red'])
        axes[1,1].set_title('Seasonal AQI Patterns')
        axes[1,1].set_ylabel('Average AQI')
        axes[1,1].tick_params(axis='x', rotation=45)
        
        # 6. Weekend vs Weekday
        weekend_data = self.df.groupby('Is_Weekend')['AQI'].mean()
        weekend_data.index = ['Weekday', 'Weekend']
        weekend_data.plot(kind='bar', ax=axes[1,2], color=['lightblue', 'lightcoral'])
        axes[1,2].set_title('Weekend vs Weekday AQI')
        axes[1,2].set_ylabel('Average AQI')
        axes[1,2].tick_params(axis='x', rotation=0)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(f'{save_path}/comprehensive_analysis.png', dpi=300, bbox_inches='tight')
            print(f"Matplotlib plots saved to {save_path}/comprehensive_analysis.png")
        
        plt.show()
        return fig

if __name__ == "__main__":
    # Example usage
    visualizer = AirQualityVisualizer(data_path='data/indian_air_quality_data.csv')
    plots = visualizer.create_comprehensive_dashboard()
    matplotlib_fig = visualizer.create_matplotlib_plots()