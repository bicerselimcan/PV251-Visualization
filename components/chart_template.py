from dash import html,dcc

def chart_template(id:str):
  return html.Div(
    className="mb-4",
    children=[
      dcc.Graph(
        id=id,
        className="h-[280px] border-radius-[8px] shadow-[0_2px_5px_rgba(0,0,0,0.1)] bg-white",
      )
    ]
  )