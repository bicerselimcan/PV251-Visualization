import dash
import pandas as pd
from dash import html, dcc, Output, Input, callback, State

# Import views
from components.dashboard_views.filters_view import render_filters_view
from components.dashboard_views.map_view import render_map_view
from components.dashboard_views.header_view import render_header
from components.dashboard_views.charts_view import render_charts_view
from components.dashboard_views.regional_view import render_regional_view
# Import IDs
from components.ids import ROAD_TYPE_CHART, COLLISION_CHART, CAR_BRAND_CHART, SANKEY_CHART, FILTER_REGION, FILTER_DATE, \
  FILTER_WEATHER, FILTER_ROAD_TYPE, FILTER_ACCIDENT_TYPE, FILTER_VEHICLE_TYPE, FILTER_AGE, FILTER_RESET, \
  SELECTED_REGION_STORAGE, MAP_VIEW_MODE_STORAGE, FILTER_SHOW_INDIVIDUAL, REGIONAL_DETAILS, MAP_PLOT

from utils.data_processing import load_and_process_data, get_filtered_data
from utils.utils import create_map, create_road_type_chart, create_collision_chart, create_car_brand_chart,create_sankey_diagram,normalize_region_name

print("Loading data...")
df = load_and_process_data()
print(f"Data loaded: {len(df)} records")
print(f"Columns: {df.columns.tolist()}")
print(f"Sample data:\n{df.head()}")

# Extract unique values for filter dropdowns
regions = sorted([r for r in df['region'].unique() if pd.notna(r)])
road_types = sorted([r for r in df['road_type'].unique() if pd.notna(r)])
accident_types = sorted([r for r in df['accident_type'].unique() if pd.notna(r)])
vehicle_types = sorted([r for r in df['vehicle_type'].unique() if pd.notna(r)])
weather_conditions = sorted([w for w in df['weather'].unique() if pd.notna(w)])

dash.register_page(__name__, path='/', name="Dashboard")

layout = html.Div(
  className="w-full h-dvh m-0 p-0",
  children=[
    render_header(),
    html.Div(
      className="flex flex-row h-[calc(100vh-120px)]",
      children=[
        render_filters_view(df, regions, weather_conditions, road_types, accident_types, vehicle_types),
        render_map_view(),
        render_charts_view()
      ],
    ),

    # Client-side storage for a selected region (used for drill-down)
    dcc.Store(id=SELECTED_REGION_STORAGE, data=None),
    # Client-side storage for map view mode ('region' or 'individual')
    dcc.Store(id=MAP_VIEW_MODE_STORAGE, data='region')
  ]
)

# Callback: Reset all filters to default values

@callback(
  [Output(FILTER_REGION, 'value'),
   Output(FILTER_DATE, 'start_date'),
   Output(FILTER_DATE, 'end_date'),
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
  # Reset all filters when button clicked
  if n_clicks > 0:
    return ('all',
            df['date'].min() if 'date' in df.columns and df['date'].notna().any() else None,
            df['date'].max() if 'date' in df.columns and df['date'].notna().any() else None,
            'all', 'all', 'all', 'all',
            [int(df['age'].min()) if 'age' in df.columns and df['age'].notna().any() else 18,
             int(df['age'].max()) if 'age' in df.columns and df['age'].notna().any() else 80],
            None)
  return dash.no_update


# Callback: Handle map clicks to select/deselect regions for drill-down
@callback(
  Output(SELECTED_REGION_STORAGE, 'data', allow_duplicate=True),
  [Input(MAP_PLOT, 'clickData')],
  [State(SELECTED_REGION_STORAGE, 'data')],
  prevent_initial_call=True
)
def update_selected_region(click_data, current_selection):
  if click_data and click_data.get('points'):
    point = click_data['points'][0]

    # Choropleth maps: location contains GADM Czech name
    if 'location' in point:
      clicked_region_gadm = point['location']
      # Convert GADM name to dataset English name
      clicked_region = normalize_region_name(clicked_region_gadm)
    else:
      # Scatter points: use customdata
      customdata = point.get('customdata')
      if isinstance(customdata, dict):
        clicked_region = customdata.get('region')
      elif isinstance(customdata, list) and len(customdata) > 0:
        if isinstance(customdata[0], dict):
          clicked_region = customdata[0].get('region')
        else:
          clicked_region = None
      else:
        clicked_region = None

    if clicked_region:
      # Toggle: click same region again to deselect
      if clicked_region == current_selection:
        return None
      return clicked_region
  return current_selection


# Callback: Update map view mode based on checkbox state
@callback(
  Output(MAP_VIEW_MODE_STORAGE, 'data'),
  [Input(FILTER_SHOW_INDIVIDUAL, 'value')]
)
def update_map_view_mode(show_individual):
  # Returns 'individual' if checked, 'region' otherwise
  return 'individual' if show_individual and 'individual' in show_individual else 'region'


# Main callback: Updates all visualizations when filters change
# All charts and map update simultaneously (global linking)
@callback(
  [Output(MAP_PLOT, 'figure'),
   Output(ROAD_TYPE_CHART, 'figure'),
   Output(COLLISION_CHART, 'figure'),
   Output(CAR_BRAND_CHART, 'figure'),
   Output(SANKEY_CHART, 'figure'),
   Output(REGIONAL_DETAILS, 'children'),
   Output(REGIONAL_DETAILS, 'className')],
  [Input(FILTER_REGION, 'value'),
   Input(FILTER_DATE, 'start_date'),
   Input(FILTER_DATE, 'end_date'),
   Input(FILTER_WEATHER, 'value'),
   Input(FILTER_ROAD_TYPE, 'value'),
   Input(FILTER_ACCIDENT_TYPE, 'value'),
   Input(FILTER_VEHICLE_TYPE, 'value'),
   Input(FILTER_AGE, 'value'),
   Input(SELECTED_REGION_STORAGE, 'data'),
   Input(MAP_VIEW_MODE_STORAGE, 'data')]
)
def update_dashboard(region, start_date, end_date, weather, road_type, accident_type,
                     vehicle_type, age_range, selected_region, map_view_mode):
  # Apply all filters to dataset
  filtered_df = get_filtered_data(df, region, start_date, end_date, weather,
                                  road_type, accident_type, vehicle_type, age_range, selected_region)

  print(f"Filtered data: {len(filtered_df)} records")

  # Check if showing individual accidents or regions
  show_individual = (map_view_mode == 'individual')

  # Create all visualizations with filtered data
  map_fig = create_map(filtered_df, selected_region, show_individual=show_individual)
  road_type_fig = create_road_type_chart(filtered_df)
  collision_fig = create_collision_chart(filtered_df)
  car_brand_fig = create_car_brand_chart(filtered_df)
  sankey_fig = create_sankey_diagram(filtered_df)

  # Regional details panel: shown when region is clicked
  regional_details = None
  details_style = "mt-5 p-5 bg-[#f8f9fa] rounded-lg "
  hidden_or_block="hidden"

  if selected_region:
    # Calculate statistics for a selected region
    region_data = filtered_df[filtered_df['region'] == selected_region]
    region_length = len(region_data)
    if region_length > 0:
      hidden_or_block = "block"
      total_accidents = region_length
      fatalities = region_data['severity'].value_counts().get('Fatal', 0)
      serious = region_data['severity'].value_counts().get('Serious', 0)
      slight = region_data['severity'].value_counts().get('Slight', 0)
      avg_age = region_data['age'].mean() if 'age' in region_data.columns and region_data['age'].notna().any() else None
      top_road_type = region_data['road_type'].mode()[0] if len(region_data['road_type'].mode()) > 0 else 'N/A'
      top_brand = region_data['car_brand'].mode()[0] if 'car_brand' in region_data.columns and len(
        region_data['car_brand'].mode()) > 0 else 'N/A'

      # Create details panel HTML
      regional_details = render_regional_view(selected_region, total_accidents, fatalities, serious, slight, avg_age, top_road_type, top_brand)

  details_style += hidden_or_block

  return map_fig, road_type_fig, collision_fig, car_brand_fig, sankey_fig, regional_details, details_style
