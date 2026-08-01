from dash import html

def render_regional_view(selected_region, total_accidents, fatalities, serious, slight, avg_age, top_road_type, top_brand):
    fatal_percent = (fatalities / total_accidents) * 100 if total_accidents > 0 else 0
    serious_percent = (serious / total_accidents) * 100 if total_accidents > 0 else 0
    slight_percent = (slight / total_accidents) * 100 if total_accidents > 0 else 0

    return html.Div(
        className="bg-white/95 backdrop-blur-md rounded-xl shadow-xl border border-slate-200 p-4 w-72 transition-all animate-fadeIn",
        children=[
            # Header with Region Name & Total
            html.Div(
                className="flex items-center justify-between border-b border-slate-100 pb-3 mb-3",
                children=[
                    html.Div(
                        children=[
                            html.P(className="text-slate-400 uppercase tracking-wider text-[10px] font-bold m-0", children="Selected Region"),
                            html.H4(className="text-slate-900 font-extrabold text-base m-0 tracking-tight flex items-center gap-1.5", children=[
                                html.Span("📍", className="text-sm"),
                                selected_region
                            ])
                        ]
                    ),
                    html.Div(
                        className="text-right bg-blue-50 border border-blue-100 rounded-lg px-2.5 py-1",
                        children=[
                            html.P(className="text-blue-500 uppercase tracking-wider text-[9px] font-bold m-0", children="Incidents"),
                            html.P(className="text-blue-700 font-extrabold text-base m-0", children=f"{total_accidents:,}")
                        ]
                    )
                ]
            ),

            # Severity Distribution Section
            html.Div(
                className="bg-slate-50/80 rounded-lg p-2.5 border border-slate-100 mb-3",
                children=[
                    html.P(className="text-[10px] text-slate-500 tracking-wider uppercase font-bold mb-2 m-0", children="Severity Breakdown"),
                    html.Div(
                        className="flex flex-col gap-1.5",
                        children=[
                            severity_div("Fatalities", "bg-red-500", fatalities, fatal_percent),
                            severity_div("Serious Injuries", "bg-amber-500", serious, serious_percent),
                            severity_div("Slight Injuries", "bg-yellow-400", slight, slight_percent),
                        ]
                    )
                ]
            ),

            # Additional Info List
            html.Div(
                className="bg-slate-50/80 rounded-lg p-2.5 border border-slate-100",
                children=[
                    html.P(className="text-[10px] text-slate-500 tracking-wider uppercase font-bold mb-2 m-0", children="Regional Insights"),
                    html.Div(
                        className="flex flex-col gap-1.5 text-xs",
                        children=[
                            insight_row("Avg Victim Age", f"{avg_age:.1f} years" if avg_age else "N/A"),
                            insight_row("Top Road Type", top_road_type),
                            insight_row("Top Vehicle Brand", top_brand)
                        ]
                    )
                ]
            )
        ]
    )

def severity_div(label: str, color: str, value: int, value_percent: float):
    return html.Div(
        className="flex items-center justify-between text-xs",
        children=[
            html.Div(
                className="flex items-center gap-1.5",
                children=[
                    html.Span(className=f"w-2 h-2 {color} rounded-full inline-block"),
                    html.Span(className="text-slate-700 font-medium", children=label),
                ]
            ),
            html.Div(
                className="flex items-center gap-1.5 font-bold text-slate-900",
                children=[
                    html.Span(children=f"{value:,}"),
                    html.Span(className="text-[10px] text-slate-500 font-normal bg-slate-200/70 rounded px-1", children=f"{value_percent:.1f}%")
                ]
            )
        ]
    )

def insight_row(label: str, value: str):
    return html.Div(
        className="flex items-center justify-between",
        children=[
            html.Span(className="text-slate-600", children=label),
            html.Span(className="text-slate-900 font-bold text-right", children=value)
        ]
    )
