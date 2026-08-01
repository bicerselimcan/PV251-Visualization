from dash import html

def render_header(total_accidents=0, total_fatalities=0, total_serious=0, avg_age=0):
    return html.Div(
        className="bg-slate-900 border-b border-slate-800 text-white px-6 py-3.5 flex flex-col md:flex-row items-center justify-between gap-4 z-20 shadow-md relative overflow-hidden",
        children=[
            # Czech Tricolor Accent Bar at the top of the header
            html.Div(
                className="absolute top-0 left-0 right-0 h-1 flex",
                children=[
                    html.Div(className="h-full w-1/2 bg-[#002b7f]"),  # Czech Blue
                    html.Div(className="h-full w-1/2 bg-[#d7141a]")   # Czech Red
                ]
            ),

            # Brand & Title
            html.Div(
                className="flex items-center gap-3 pt-1",
                children=[
                    html.Div(
                        className="w-10 h-10 rounded-xl bg-gradient-to-br from-[#002b7f]/40 to-[#d7141a]/40 border border-slate-700 flex items-center justify-center text-2xl shadow-inner",
                        children="🇨🇿"
                    ),
                    html.Div(
                        children=[
                            html.H1(
                                className="text-xl md:text-2xl font-extrabold tracking-tight text-white m-0 flex items-center gap-2",
                                children=[
                                    "Czechia Road Safety Analytics",
                                    html.Span("PV251", className="text-xs font-semibold px-2 py-0.5 rounded bg-blue-600/30 text-blue-300 border border-blue-500/40")
                                ]
                            ),
                            html.P(
                                className="text-slate-400 text-xs md:text-sm m-0 mt-0.5",
                                children="National Traffic Incident & Geographic Hotspot Explorer"
                            )
                        ]
                    )
                ]
            ),

            # KPI Counters Header Grid
            html.Div(
                className="grid grid-cols-2 sm:grid-cols-4 gap-3 w-full md:w-auto pt-1",
                children=[
                    # KPI 1: Total Incidents
                    html.Div(
                        className="bg-slate-800/80 border border-slate-700/60 rounded-xl px-3.5 py-1.5 flex items-center gap-2.5 shadow-sm",
                        children=[
                            html.Div(className="w-8 h-8 rounded-lg bg-blue-500/20 text-blue-400 flex items-center justify-center text-sm font-bold", children="🚗"),
                            html.Div(
                                children=[
                                    html.P(className="text-slate-400 text-[10px] uppercase font-bold m-0 tracking-wider", children="Total Incidents"),
                                    html.P(id="kpi-total-incidents", className="text-white text-sm font-extrabold m-0", children=f"{total_accidents:,}")
                                ]
                            )
                        ]
                    ),

                    # KPI 2: Fatalities
                    html.Div(
                        className="bg-slate-800/80 border border-slate-700/60 rounded-xl px-3.5 py-1.5 flex items-center gap-2.5 shadow-sm",
                        children=[
                            html.Div(className="w-8 h-8 rounded-lg bg-red-500/20 text-red-400 flex items-center justify-center text-sm font-bold", children="⚠️"),
                            html.Div(
                                children=[
                                    html.P(className="text-slate-400 text-[10px] uppercase font-bold m-0 tracking-wider", children="Fatalities"),
                                    html.P(id="kpi-total-fatalities", className="text-red-400 text-sm font-extrabold m-0", children=f"{total_fatalities:,}")
                                ]
                            )
                        ]
                    ),

                    # KPI 3: Serious Injuries
                    html.Div(
                        className="bg-slate-800/80 border border-slate-700/60 rounded-xl px-3.5 py-1.5 flex items-center gap-2.5 shadow-sm",
                        children=[
                            html.Div(className="w-8 h-8 rounded-lg bg-amber-500/20 text-amber-400 flex items-center justify-center text-sm font-bold", children="🏥"),
                            html.Div(
                                children=[
                                    html.P(className="text-slate-400 text-[10px] uppercase font-bold m-0 tracking-wider", children="Serious Injuries"),
                                    html.P(id="kpi-total-serious", className="text-amber-400 text-sm font-extrabold m-0", children=f"{total_serious:,}")
                                ]
                            )
                        ]
                    ),

                    # KPI 4: Avg Age
                    html.Div(
                        className="bg-slate-800/80 border border-slate-700/60 rounded-xl px-3.5 py-1.5 flex items-center gap-2.5 shadow-sm",
                        children=[
                            html.Div(className="w-8 h-8 rounded-lg bg-indigo-500/20 text-indigo-400 flex items-center justify-center text-sm font-bold", children="👤"),
                            html.Div(
                                children=[
                                    html.P(className="text-slate-400 text-[10px] uppercase font-bold m-0 tracking-wider", children="Avg Victim Age"),
                                    html.P(id="kpi-avg-age", className="text-indigo-300 text-sm font-extrabold m-0", children=f"{avg_age:.1f} yrs")
                                ]
                            )
                        ]
                    )
                ]
            )
        ]
    )