import dash
import pandas as pd
from dash import html, dcc, Output, Input, callback, State

# Import views
from components.dashboard_views.header_view import render_header
from components.dashboard_views.charts_view import render_charts_view
from components.dashboard_views.filters_view import render_filters_view, render_content
from components.dashboard_views.map_view import render_map_view
from components.dashboard_views.regional_view import render_regional_view

# Import IDs
from components.ids import ROAD_TYPE_CHART, COLLISION_CHART, CAR_BRAND_CHART, SANKEY_CHART, FILTER_REGION, FILTER_DATE, \
  FILTER_WEATHER, FILTER_ROAD_TYPE, FILTER_ACCIDENT_TYPE, FILTER_VEHICLE_TYPE, FILTER_AGE, FILTER_RESET, \
  SELECTED_REGION_STORAGE, MAP_VIEW_MODE_STORAGE, FILTER_SHOW_INDIVIDUAL, REGIONAL_DETAILS, \
  MAP_CLUSTERING_LAYER, MAP_REGIONAL_LAYER

from utils.create_charts import create_road_type_chart, create_collision_chart, create_car_brand_chart, \
  create_sankey_diagram, normalize_region_name, get_geojson_region, get_geojson_cluster
from utils.data_processing import load_and_process_data, get_filtered_data
from utils.utils import load_geojson

print("Loading data...")
df = load_and_process_data()
print(f"Data loaded: {len(df)} records")

# Extract unique values for filter dropdowns
regions = sorted([r for r in df['region'].unique() if pd.notna(r)])
road_types = sorted([r for r in df['road_type'].unique() if pd.notna(r)])
accident_types = sorted([r for r in df['accident_type'].unique() if pd.notna(r)])
vehicle_types = sorted([r for r in df['vehicle_type'].unique() if pd.notna(r)])
weather_conditions = sorted([w for w in df['weather'].unique() if pd.notna(w)])

dash.register_page(__name__, path='/', name="Dashboard")

layout = html.Div(
  className="flex flex-col h-screen w-full overflow-hidden bg-slate-900",
  children=[
    # Top Header Component with KPIs
    render_header(),

    # Main Grid Layout
    html.Div(
      className="relative w-full flex-grow min-h-0 flex flex-col overflow-y-auto lg:overflow-hidden lg:grid lg:grid-cols-12 bg-slate-50",
      children=[
        render_filters_view(df, regions, weather_conditions, road_types, accident_types, vehicle_types),
        render_map_view(),
        render_charts_view()
      ],
    ),

    # Client-side storage
    dcc.Store(id=SELECTED_REGION_STORAGE, data=None),
    dcc.Store(id=MAP_VIEW_MODE_STORAGE, data='region')
  ]
)

@callback(
  [Output(FILTER_REGION, 'value'),
   Output(FILTER_DATE, 'value'),
   Output(FILTER_WEATHER, 'value'),
   Output(FILTER_ROAD_TYPE, 'value'),
   Output(FILTER_ACCIDENT_TYPE, 'value'),
   Output(FILTER_VEHICLE_TYPE, 'value'),
   Output(FILTER_AGE, 'value'),
   Output(SELECTED_REGION_STORAGE, 'data')],
  [Input(FILTER_RESET, 'n_clicks')],
  prevent_initial_call=True
)
def reset_filters(n_clicks):
  if n_clicks > 0:
    min_date = df['date'].min() if 'date' in df.columns and df['date'].notna().any() else None
    max_date = df['date'].max() if 'date' in df.columns and df['date'].notna().any() else None
    min_age = int(df['age'].min()) if 'age' in df.columns and df['age'].notna().any() else 18
    max_age = int(df['age'].max()) if 'age' in df.columns and df['age'].notna().any() else 80

    return ('all', [min_date, max_date], 'all', 'all', 'all', 'all', [min_age, max_age], None)
  return dash.no_update

@callback(
  Output(MAP_VIEW_MODE_STORAGE, 'data'),
  [Input(FILTER_SHOW_INDIVIDUAL, 'checked')]
)
def update_map_view_mode(show_individual):
  return 'individual' if show_individual else 'region'

@callback(
    Output('filters-view', 'children'),
    Input('screen-size', 'data'),
    prevent_initial_call=True
)
def update_filters_view(screen_size):
    is_mobile = screen_size['is_mobile']
    return [render_content(is_mobile, df, regions, weather_conditions, road_types, accident_types, vehicle_types)]

# Main callback: Updates all visualizations + top KPI metric counters
@callback(
  [Output(ROAD_TYPE_CHART, 'spec'),
   Output(COLLISION_CHART, 'spec'),
   Output(CAR_BRAND_CHART, 'spec'),
   Output(SANKEY_CHART, 'figure'),
   Output(REGIONAL_DETAILS, 'children'),
   Output(MAP_REGIONAL_LAYER, "data"),
   Output(MAP_CLUSTERING_LAYER, "data"),
   Output("kpi-total-incidents", "children"),
   Output("kpi-total-fatalities", "children"),
   Output("kpi-total-serious", "children"),
   Output("kpi-avg-age", "children")
  ],
  [Input(FILTER_REGION, 'value'),
   Input(FILTER_DATE, 'value'),
   Input(FILTER_WEATHER, 'value'),
   Input(FILTER_ROAD_TYPE, 'value'),
   Input(FILTER_ACCIDENT_TYPE, 'value'),
   Input(FILTER_VEHICLE_TYPE, 'value'),
   Input(FILTER_AGE, 'value'),
   Input(SELECTED_REGION_STORAGE, 'data'),
   Input(MAP_VIEW_MODE_STORAGE, 'data')]
)
def update_dashboard(region, date_range, weather, road_type, accident_type,
                     vehicle_type, age_range, selected_region, map_view_mode):
  selected_region = normalize_region_name(selected_region)
  show_individual = (map_view_mode == 'individual')

  start_date = date_range[0] if isinstance(date_range, (list, tuple)) and len(date_range) > 0 else None
  end_date = date_range[1] if isinstance(date_range, (list, tuple)) and len(date_range) > 1 else None

  filtered_df = get_filtered_data(df, region, start_date, end_date, weather,
                                  road_type, accident_type, vehicle_type, age_range, selected_region)

  # KPI calculations
  total_incidents = len(filtered_df)
  total_fatalities = filtered_df['severity'].value_counts().get('Fatal', 0) if total_incidents > 0 else 0
  total_serious = filtered_df['severity'].value_counts().get('Serious', 0) if total_incidents > 0 else 0
  avg_age_val = filtered_df['age'].mean() if total_incidents > 0 and 'age' in filtered_df.columns and filtered_df['age'].notna().any() else 0.0

  kpi_incidents_str = f"{total_incidents:,}"
  kpi_fatalities_str = f"{total_fatalities:,}"
  kpi_serious_str = f"{total_serious:,}"
  kpi_avg_age_str = f"{avg_age_val:.1f} yrs" if avg_age_val > 0 else "N/A"

  geojson_cluster = None
  regional_details = html.Div()

  if selected_region and total_incidents > 0:
      fatalities = filtered_df['severity'].value_counts().get('Fatal', 0)
      serious = filtered_df['severity'].value_counts().get('Serious', 0)
      slight = filtered_df['severity'].value_counts().get('Slight', 0)
      avg_age = filtered_df['age'].mean() if 'age' in filtered_df.columns and filtered_df['age'].notna().any() else None
      top_road_type = filtered_df['road_type'].mode()[0] if len(filtered_df['road_type'].mode()) > 0 else 'N/A'
      top_brand = filtered_df['car_brand'].mode()[0] if 'car_brand' in filtered_df.columns and len(filtered_df['car_brand'].mode()) > 0 else 'N/A'
      
      if not show_individual:
        regional_details = render_regional_view(selected_region, total_incidents, fatalities, serious, slight, avg_age, top_road_type, top_brand)

  if not show_individual:
    if selected_region:
         filtered_without_region = get_filtered_data(df, region, start_date, end_date, weather,
                                                road_type, accident_type, vehicle_type, age_range, None)
    else:
         filtered_without_region = filtered_df
         
    geojson_region = get_geojson_region(filtered_without_region)
  else:
    geojson_region = load_geojson()
    geojson_cluster = get_geojson_cluster(filtered_df)

  road_type_fig = create_road_type_chart(filtered_df)
  collision_fig = create_collision_chart(filtered_df)
  car_brand_fig = create_car_brand_chart(filtered_df)
  sankey_fig = create_sankey_diagram(filtered_df)

  return (
    road_type_fig.to_dict(format="vega"),
    collision_fig.to_dict(format="vega"),
    car_brand_fig.to_dict(format="vega"),
    sankey_fig,
    regional_details,
    geojson_region,
    geojson_cluster,
    kpi_incidents_str,
    kpi_fatalities_str,
    kpi_serious_str,
    kpi_avg_age_str
  )
