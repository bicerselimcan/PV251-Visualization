import numpy as np
from dash import html, Output, Input, callback, State, dcc, clientside_callback
from components.ids import REGIONAL_DETAILS, SELECTED_REGION_STORAGE, MAP_REGIONAL_LAYER, MAP_CLUSTERING_LAYER, \
  MAP_VIEW_MODE_STORAGE
import dash_leaflet as dl
from dash_extensions.javascript import assign, arrow_function

from utils.utils import load_geojson

MAP_RESIZE_INTERVAL = "map-resize-interval"
MAP_DUMMY_STORE = "map-dummy-store"

clientside_callback(
    """
    function(n) {
      if (!n) return '';
      setTimeout(function(){ window.dispatchEvent(new Event('resize')); }, 200);
      return '';
    }
    """,
    Output(MAP_DUMMY_STORE, "data"),
    Input(MAP_RESIZE_INTERVAL, "n_intervals")
)

colorscale = ["#FFEDA0", "#FED976", "#FEB24C", "#FD8D3C", "#FC4E2A", "#E31A1C", "#BD0026", "#800026"]
classes = np.linspace(0, 1, len(colorscale)).tolist()

# JavaScript handler to bind sticky Leaflet tooltips displaying region names on cursor hover!
on_each_feature = assign("""function(feature, layer) {
    if (feature.properties && feature.properties.NAME_1) {
        layer.bindTooltip(feature.properties.NAME_1, {
            permanent: false,
            sticky: true,
            direction: "auto",
            className: "leaflet-region-tooltip"
        });
    }
}""")

def render_map_view():
    gradient_css = f"linear-gradient(to right, {', '.join(colorscale)})"

    style_handle = assign("""function(feature, context){
        const {classes, colorscale, style, colorProp} = context.hideout; 
        const value = feature.properties[colorProp];
        var styleCopy = Object.assign({}, style);
        for (let i = 0; i < classes.length; ++i) {
            if (value > classes[i]) {
                styleCopy.fillColor = colorscale[i];
            }
        }
        return styleCopy;
    }""")

    return html.Div(
        className="col-span-12 lg:col-span-6 w-full flex flex-col relative h-[520px] lg:h-full bg-slate-100 border-r border-slate-200",
        children=[
            dcc.Store(id=MAP_DUMMY_STORE),
            dcc.Interval(id=MAP_RESIZE_INTERVAL, interval=500, max_intervals=1),

            # Map Overlay Header Badge - positioned at left-16 to avoid Leaflet +/- zoom buttons collision!
            html.Div(
                className="absolute top-3 left-16 z-[1000] bg-white/95 backdrop-blur-md px-3.5 py-1.5 rounded-xl shadow-md border border-slate-200/80 flex items-center gap-2 pointer-events-none",
                children=[
                    html.Span("🗺️", className="text-base"),
                    html.Div(
                        children=[
                            html.H4(className="text-slate-900 text-[11px] font-extrabold uppercase tracking-wider m-0", children="Geographic Hotspots"),
                            html.P(className="text-slate-500 text-[10px] m-0 font-medium", children="Hover region for name • Click for stats")
                        ]
                    )
                ]
            ),

            dl.Map(
                id="leaflet-map",
                className="flex-1 w-full min-h-0",
                center=(49.8175, 15.4730),
                zoom=7,
                children=[
                    dl.Pane(name="highlight_pane", style={"zIndex": 650, "pointerEvents": "none"}),
                    dl.TileLayer(
                        url="https://{s}.basemaps.cartocdn.com/light_nolabels/{z}/{x}/{y}{r}.png"
                    ),

                    dl.GeoJSON(
                        id=MAP_CLUSTERING_LAYER,
                        cluster=True,
                        superClusterOptions={"radius": 150},
                    ),

                    dl.GeoJSON(
                        id=MAP_REGIONAL_LAYER,
                        data=load_geojson(),
                        style=style_handle,
                        zoomToBounds=False,
                        onEachFeature=on_each_feature,  # Binds hover tooltip showing region name directly on layer!
                        hoverStyle=arrow_function(dict(weight=4, color="#002b7f", dashArray="")),
                        hideout={
                            "colorscale": colorscale,
                            "classes": classes,
                            "style": {
                                "weight": 1.5,
                                "opacity": 1,
                                "color": "#475569",
                                "fillColor": "white",
                                "fillOpacity": 0.85
                            },
                            "colorProp": "density",
                            "selected": []
                        },
                    ),
                    dl.GeoJSON(
                        id="geojson-highlight",
                        options=dict(interactive=False, pane="highlight_pane"),
                        style=dict(color="#002b7f", weight=3.5, opacity=1, fillOpacity=0)
                    ),

                    # Color density legend card
                    html.Div(
                        className="leaflet-control absolute bottom-5 left-5 z-[1000] bg-white/95 backdrop-blur-md p-3 rounded-xl shadow-lg border border-slate-200 w-56",
                        children=[
                            html.Div(
                                className="font-bold text-xs text-slate-800 mb-1.5 flex items-center justify-between",
                                children=[
                                    html.Span("Accident Density Score"),
                                    html.Span("Hotspot", className="text-[10px] text-red-600 bg-red-50 px-1.5 py-0.5 rounded border border-red-100 font-semibold")
                                ]
                            ),
                            html.Div(
                                className="w-full h-3 rounded-full overflow-hidden shadow-inner",
                                style={"background": gradient_css}
                            ),
                            html.Div(
                                className="flex justify-between mt-1 text-[10px] font-semibold text-slate-500",
                                children=[
                                    html.Span("Low"),
                                    html.Span("Medium"),
                                    html.Span("High Risk")
                                ]
                            )
                        ]
                    ),

                    # Regional details drill-down panel
                    html.Div(
                        id=REGIONAL_DETAILS,
                        className='z-[1001] top-4 right-4 absolute',
                    )
                ],
            ),
        ]
    )

@callback(
    [Output(MAP_REGIONAL_LAYER, 'hideout')],
    [Input(MAP_VIEW_MODE_STORAGE, 'data')]
)
def update_map_view_mode_style(view_mode):
    isRegion = (view_mode == 'region')
    if isRegion:
        return {
            "colorscale": colorscale,
            "classes": classes,
            "style": {
                "weight": 1.5,
                "opacity": 1,
                "color": "#475569",
                "fillColor": "white",
                "fillOpacity": 0.85
            },
            "colorProp": "density",
            "selected": []
        },
    else:
        return {
            "colorscale": colorscale,
            "classes": classes,
            "style": {
                "weight": 1.5,
                "opacity": 1,
                "color": "#475569",
                "fillColor": "white",
                "fillOpacity": 0
            },
            "colorProp": "density",
            "selected": []
        },

@callback(
    [
        Output(SELECTED_REGION_STORAGE, 'data', allow_duplicate=True),
        Output("geojson-highlight", "data")
    ],
    [Input(MAP_REGIONAL_LAYER, 'n_clicks')],
    [Input("geojson-highlight", 'n_clicks')],
    [
        State(MAP_VIEW_MODE_STORAGE, 'data'),
        State(MAP_REGIONAL_LAYER, 'clickData'),
        State(SELECTED_REGION_STORAGE, 'data'),
    ],
    prevent_initial_call=True
)
def update_selected_region(_, i, view_mode, click_data, current_selection):
    if not click_data:
        return None, None

    clicked_region = click_data["properties"]['NAME_1']

    if clicked_region == current_selection:
        return None, None

    return clicked_region, click_data
