from dash import html, dcc
from components.chart_template import chart_template
from components.ids import ROAD_TYPE_CHART, COLLISION_CHART, CAR_BRAND_CHART, SANKEY_CHART


def render_charts_view():
    return html.Div(
      className="w-[35%] float-left p-5 h-[calc(100vh-120px)] overflow-y-auto box-border",
      children=[
        html.H4(
          className="mb-4 text-[#2c3e50] text-xl font-bold border-b-2  border-color-[#bdc3c7] pb-3",
          children="Analytics Panel",
        ),
        chart_template(ROAD_TYPE_CHART),
        chart_template(COLLISION_CHART),
        chart_template(CAR_BRAND_CHART),
        chart_template(SANKEY_CHART),
      ]
    )