from dash import html, dcc
import dash_vega_components as dvc
from components.chart_template import chart_template
from components.ids import ROAD_TYPE_CHART, COLLISION_CHART, CAR_BRAND_CHART, SANKEY_CHART

def render_charts_view():
    return html.Div(
        className="col-span-12 lg:col-span-4 p-4 lg:p-6 lg:overflow-y-auto flex flex-col gap-5 bg-slate-50",
        children=[
            # Header Title
            html.Div(
                className="flex items-center justify-between border-b border-slate-200 pb-3",
                children=[
                    html.Div(
                        children=[
                            html.H3(
                                className="text-slate-900 text-lg font-bold tracking-tight m-0 flex items-center gap-2",
                                children=[
                                    html.Span("📈", className="text-xl"),
                                    "Analytics Dashboard"
                                ]
                            ),
                            html.P(
                                className="text-slate-500 text-xs m-0 mt-0.5",
                                children="Interactive breakdown of Czechia road accident metrics"
                            )
                        ]
                    )
                ]
            ),

            # Card 1: Road Type Chart
            html.Div(
                className="analytics-card flex flex-col gap-2",
                children=[
                    html.Div(
                        className="flex items-center justify-between border-b border-slate-100 pb-2",
                        children=[
                            html.H4(className="text-slate-800 text-sm font-semibold m-0", children="Road Type Frequency"),
                            html.Span(className="text-xs text-slate-400 font-medium", children="Top 8 Types")
                        ]
                    ),
                    dcc.Loading(
                        type="circle",
                        color="#3b82f6",
                        children=dvc.Vega(
                            id=ROAD_TYPE_CHART,
                            className="w-full",
                            opt={"renderer": "svg", "actions": False}
                        )
                    )
                ]
            ),

            # Card 2: Collision Type Donut Chart
            html.Div(
                className="analytics-card flex flex-col gap-2",
                children=[
                    html.Div(
                        className="flex items-center justify-between border-b border-slate-100 pb-2",
                        children=[
                            html.H4(className="text-slate-800 text-sm font-semibold m-0", children="Collision Type Distribution"),
                            html.Span(className="text-xs text-slate-400 font-medium", children="Share %")
                        ]
                    ),
                    dcc.Loading(
                        type="circle",
                        color="#3b82f6",
                        children=dvc.Vega(
                            id=COLLISION_CHART,
                            className="w-full",
                            opt={"renderer": "svg", "actions": False}
                        )
                    )
                ]
            ),

            # Card 3: Car Brand Safety
            html.Div(
                className="analytics-card flex flex-col gap-2",
                children=[
                    html.Div(
                        className="flex items-center justify-between border-b border-slate-100 pb-2",
                        children=[
                            html.H4(className="text-slate-800 text-sm font-semibold m-0", children="Car Brand Safety & Severity"),
                            html.Span(className="text-xs text-slate-400 font-medium", children="Top Brands")
                        ]
                    ),
                    dcc.Loading(
                        type="circle",
                        color="#3b82f6",
                        children=dvc.Vega(
                            id=CAR_BRAND_CHART,
                            className="w-full",
                            opt={"renderer": "svg", "actions": False}
                        )
                    )
                ]
            ),

            # Card 4: Sankey Flow Diagram
            html.Div(
                className="analytics-card flex flex-col gap-2 mb-4",
                children=[
                    html.Div(
                        className="flex items-center justify-between border-b border-slate-100 pb-2",
                        children=[
                            html.H4(className="text-slate-800 text-sm font-semibold m-0", children="Collision Flow → Severity"),
                            html.Span(className="text-xs text-slate-400 font-medium", children="Sankey Flow")
                        ]
                    ),
                    dcc.Loading(
                        type="circle",
                        color="#3b82f6",
                        children=chart_template(SANKEY_CHART)
                    )
                ]
            )
        ]
    )