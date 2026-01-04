from dash import html, dcc

from components.ids import MAP_PLOT, REGIONAL_DETAILS


def render_map_view():
  return html.Div(
    className="w-[45%] float-left p-5",  # Adjust width as needed
    children=[
      html.Div(
        children=[
          html.H4(
            className="mb-4 text-[#34495e] text-2xl font-bold",
            children="Czechia Map - Accident Hotspots"
          ),
          dcc.Graph(
            id=MAP_PLOT,  # Map visualization (choropleth or scatter)
            className="h-[ calc(100vh-250px)] rounded-lg shadow-[0_4px_8px_rgba(0,0,0,0.1)] bg-white",
          )
        ]
      ),
      # Regional details panel: appears below map when region is clicked
      html.Div(
        id=REGIONAL_DETAILS,  # Populated by callback when region selected
        className="mt-5 p-5 bg-[#f8f9fa] rounded-lg shadow-[0_4px_8px_rgba(0,0,0,0.1)] hidden",
      )
    ],
  )
