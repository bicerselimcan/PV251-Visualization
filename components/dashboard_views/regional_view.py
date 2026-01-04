from dash import html
def render_regional_view(selected_region, total_accidents, fatalities, serious, slight, avg_age, top_road_type, top_brand):
    return html.Div(
      children=[
        html.H4(
          className="text-[#2c3e50] mb-4 text-xl font-bold",
          children=f"Regional Details: {selected_region}",
        ),
        html.Div(
          children=[
            html.P(
              className="mb-2 text-sm",
              children=[
                html.Strong("Total Accidents: "),
                f"{total_accidents:,}"],
            ),
            html.P(
              className="mb-2 text-[#e74c3c] text-sm",
              children=[
                html.Strong("Fatal: "),
                f"{fatalities} ({fatalities / total_accidents * 100:.1f}%)"
              ],
            ),
            html.P(
              className="mb-2 text-[#e67e22] text-sm",
              children=[
                html.Strong("Serious: "),
                f"{serious} ({serious / total_accidents * 100:.1f}%)"
              ],
            ),
            html.P(
              className="mb-2 text-[#f1c40f] text-sm",
              children=[
                html.Strong("Slight: "),
                f"{slight} ({slight / total_accidents * 100:.1f}%)"
              ],

            ),
            html.P(
              className="mb-2 text-sm",
              children=[
                html.Strong("Average Driver Age: "),
                f"{avg_age:.1f}" if avg_age else "N/A"
              ],
            ),
            html.P(
              className="mb-2 text-sm",
              children=[
                html.Strong("Most Common Road Type: "),
                top_road_type
              ],
            ),
            html.P(
              className="mb-2 text-sm",
              children=[
                html.Strong("Top Car Brand: "),
                top_brand
              ],
            )
          ]
        )
      ]
    )