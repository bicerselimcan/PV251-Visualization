from dash import html, dcc, Output, Input, clientside_callback
import dash_mantine_components as dmc
from components.filter_dropwdown import filter_dropdown
from components.ids import FILTER_REGION, FILTER_WEATHER, FILTER_ROAD_TYPE, FILTER_ACCIDENT_TYPE, FILTER_VEHICLE_TYPE, \
  FILTER_DATE, FILTER_AGE, FILTER_SHOW_INDIVIDUAL, FILTER_RESET

def render_content(is_mobile, df, regions, weather_conditions, road_types, accident_types, vehicle_types):
  min_age = int(df['age'].min()) if 'age' in df.columns and df['age'].notna().any() else 18
  max_age = int(df['age'].max()) if 'age' in df.columns and df['age'].notna().any() else 80

  content = [
    # Sidebar Header Title (Cleaned up, Live Query badge removed)
    html.Div(
      className="hidden lg:flex col-span-12 mb-4 pb-3 border-b border-slate-700/60 items-center justify-between",
      children=[
        html.H3(
          className="text-white text-base font-bold m-0 tracking-wide flex items-center gap-2",
          children=[
            html.Span("🎛️", className="text-lg"),
            "Filter Controls"
          ]
        ),
      ]
    ),

    # Individual Accidents Toggle
    html.Div(
      className="col-span-12 mb-3 bg-slate-800/60 p-2.5 rounded-lg border border-slate-700/50",
      children=[
        dmc.Checkbox(
          id=FILTER_SHOW_INDIVIDUAL,
          label="Show Individual Pin Points",
          checked=False,
          className="text-slate-200 font-medium text-xs"
        )
      ]
    ),

    filter_dropdown(FILTER_REGION, "Region:", regions),

    # Date Range Picker with withinPortal=True to prevent calendar clipping!
    html.Div(
      className='col-span-12 sm:col-span-6 md:col-span-4 lg:col-span-12 mb-3',
      children=[
        dmc.DatePickerInput(
          id=FILTER_DATE,
          type='range',
          label='Date Range:',
          valueFormat="YYYY-MM-DD",
          popoverProps={"withinPortal": True},  # React Portal prevents calendar dropdown clipping!
          value=[
            df['date'].min() if 'date' in df.columns and df['date'].notna().any() else None,
            df['date'].max() if 'date' in df.columns and df['date'].notna().any() else None,
          ],
          className="w-full"
        ),
      ]
    ),

    filter_dropdown(FILTER_WEATHER, "Weather Condition:", weather_conditions),
    filter_dropdown(FILTER_ROAD_TYPE, "Road Type:", road_types),
    filter_dropdown(FILTER_ACCIDENT_TYPE, "Accident Type:", accident_types),
    filter_dropdown(FILTER_VEHICLE_TYPE, "Vehicle Category:", vehicle_types),

    # Age Range Slider
    html.Div(
      className='col-span-12 mt-2 mb-4 bg-slate-800/40 p-3 rounded-lg border border-slate-700/40',
      children=[
        html.Label(
          className="font-semibold block text-slate-300 text-xs mb-2 tracking-wide uppercase",
          children="Victim Age Range"
        ),
        dmc.RangeSlider(
          id=FILTER_AGE,
          domain=[min_age, max_age],
          value=[min_age, max_age],
          marks=[
            {"value": i, "label": str(i)} for i in range(min_age, max_age + 1, 20)
          ],
          mb=25,
          color="blue"
        )
      ],
    ),

    # Reset Button with Czech flag inspired gradient
    dmc.Button(
      id=FILTER_RESET,
      variant="gradient",
      gradient={"from": "#d7141a", "to": "#002b7f", "deg": 105},
      className="col-span-12 w-full font-bold shadow-md hover:brightness-110 transition-all rounded-lg py-2.5 text-xs uppercase tracking-wider",
      children='🔄 Reset All Filters',
      n_clicks=0,
    ),
  ]

  if is_mobile:
    return dmc.Accordion(
      className="lg:hidden col-span-12 bg-slate-900 text-white",
      variant="contained",
      children=[
        dmc.AccordionItem(
          className="text-white border-slate-800",
          children=[
            dmc.AccordionControl(
              className="text-white text-base font-bold bg-slate-900",
              children="🎛️ Filter Controls"
            ),
            dmc.AccordionPanel(
              className="bg-slate-900 p-3",
              children=content,
            )
          ],
          value="filters"
        )
      ],
    )

  return html.Div(
    className="hidden lg:inline col-span-12 p-4",
    children=content,
  )

def render_filters_view(df, regions, weather_conditions, road_types, accident_types, vehicle_types):
  return html.Div(
    className='col-span-12 lg:col-span-2 lg:h-full m-0 bg-[#0f172a] text-slate-200 dark-sidebar border-r border-slate-800 lg:overflow-y-auto sticky top-0 z-10 grid grid-cols-12 auto-rows-min gap-y-1',
    children=[
      dcc.Store(id='screen-size'),
      dcc.Interval(id='init-resize-listener', max_intervals=1, interval=500),
      html.Button(id='resize-trigger', style={'display': 'none'}),

      html.Div(
        id='filters-view',
        className="contents",
        children=[
          render_content(True, df, regions, weather_conditions, road_types, accident_types, vehicle_types),
        ]
      )
    ],
  )

clientside_callback(
    """
    function(n) {
        if (!n) return window.dash_clientside.no_update;
        const triggerResize = () => {
            const btn = document.getElementById('resize-trigger');
            if (btn) btn.click();
        };
        window.addEventListener('resize', triggerResize);
        setTimeout(triggerResize, 100);
        return true;
    }
    """,
    Output('init-resize-listener', 'disabled'),
    Input('init-resize-listener', 'n_intervals')
)

clientside_callback(
    """
    function(n) {
        const w = window.innerWidth || document.documentElement.clientWidth || document.body.clientWidth;
        const b = { sm: 640, md: 768, lg: 1024, xl: 1280, "2xl": 1536 };
        let bp = 'xs';
        if (w >= b["2xl"]) bp = '2xl';
        else if (w >= b["xl"]) bp = 'xl';
        else if (w >= b["lg"]) bp = 'lg';
        else if (w >= b["md"]) bp = 'md';
        else if (w >= b["sm"]) bp = 'sm';
        
        const is_mobile = w < b["lg"];
        const new_data = { width: w, breakpoint: bp, is_mobile: is_mobile };
        
        if (window.prev_screen_size && window.prev_screen_size.is_mobile === is_mobile) {
            return window.dash_clientside.no_update;
        }
        window.prev_screen_size = new_data;
        return new_data;
    }
    """,
    Output('screen-size', 'data'),
    Input('resize-trigger', 'n_clicks'),
)
