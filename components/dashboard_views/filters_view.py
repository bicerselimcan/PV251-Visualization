from dash import html, dcc
from components.filter_dropwdown import filter_dropdown
from components.ids import FILTER_REGION, FILTER_WEATHER, FILTER_ROAD_TYPE, FILTER_ACCIDENT_TYPE, FILTER_VEHICLE_TYPE, \
  FILTER_DATE, FILTER_AGE, FILTER_SHOW_INDIVIDUAL, FILTER_RESET


def render_filters_view(df, regions, weather_conditions,road_types, accident_types, vehicle_types):
    return html.Div(
      className='w-1/5 float-left p-5 bg-[#ecf0f1] h-[calc(100vh - 120px)] overflow-y-auto shadow-[2px_0_8px_rgba(0,0,0,0.1)]',
      children=[
        html.H3(
          className="mb-5 text-[#34495e] text-xl border-b-2 border-[#bdc3c7] pb-3 font-bold",
          children="Filters",
        ),
        # Map view toggle: switches between region choropleth and individual accident bubbles
        html.Label(
          className="font-bold block text-[#2c3e50] mb-2",
          children="Map View:",
        ),
        html.Div(
          className="mb-6 p-2 bg-white rounded-md",
          children=[
            dcc.Checklist(
              id=FILTER_SHOW_INDIVIDUAL,
              className="text-[#34495e] ",
              options=[{'label': ' Show Individual Accidents', 'value': 'individual'}],
              value=[],  # Default: unchecked (region view)
            )
          ]
        ),

        html.Hr(
          className='mb-6 border border-[#bdc3c7]',
        ),

        filter_dropdown(FILTER_REGION,"Region:", regions),

        html.Label(
          className="font-bold mt-4 block text-[#2c3e50] mb-2",
          children="Date Range:",
        ),
        dcc.DatePickerRange(
          id=FILTER_DATE,
          className="mb-6 bg-white",
          start_date=df['date'].min() if 'date' in df.columns and df['date'].notna().any() else None,
          end_date=df['date'].max() if 'date' in df.columns and df['date'].notna().any() else None,
          display_format='YYYY-MM-DD',
        ),
        filter_dropdown(FILTER_WEATHER,"Weather:", weather_conditions),
        filter_dropdown(FILTER_ROAD_TYPE,"Road Type:", road_types),
        filter_dropdown(FILTER_ACCIDENT_TYPE,"Accident Type:", accident_types),
        filter_dropdown(FILTER_VEHICLE_TYPE,"Vehicle Type:", vehicle_types),

        html.Label(
          className="font-bold mt-4 block text-[#2c3e50]",
          children="Age Range:"
        ),
        html.Div(
          className='mb-6',
          children=[
            dcc.RangeSlider(
                id=FILTER_AGE,
                min=int(df['age'].min()) if 'age' in df.columns and df['age'].notna().any() else 18,
                max=int(df['age'].max()) if 'age' in df.columns and df['age'].notna().any() else 80,
                value=[int(df['age'].min()) if 'age' in df.columns and df['age'].notna().any() else 18,
                       int(df['age'].max()) if 'age' in df.columns and df['age'].notna().any() else 80],
                marks={i: str(i) for i in range(18, 81, 10)},
                tooltip={"placement": "bottom", "always_visible": True}
            )
          ],
        ),

        html.Button(
          id=FILTER_RESET,
          className='w-full p-3 mt-6 bg-[#e74c3c] text-white border-none rounded-md cursor-pointer font-semibold text-lg hover:bg-[#c0392b] transition-colors',
          children='Reset Filters',
          n_clicks=0,
        )

      ],
    )