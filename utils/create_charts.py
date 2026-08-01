import plotly.graph_objects as go
import plotly.express as px
import dash_leaflet.express as dlx

import altair as alt
alt.data_transformers.enable("vegafusion")

import pandas as pd
from pandas import DataFrame

from utils.utils import normalize_region_name, load_geojson

SEVERITY_COLORS = {
    'Slight': '#f59e0b',   # Amber/Yellow
    'Serious': '#f97316',  # Orange
    'Fatal': '#ef4444'     # Bright Red
}

def get_data_aggregated_by_region(map_df):
    if map_df.empty:
        return pd.DataFrame(columns=['region', 'color_norm', 'density_score'])

    weights = {'Fatal': 6, 'Serious': 3, 'Slight': 1}

    work_df = map_df.copy()
    work_df['accident_score'] = work_df['severity'].map(weights).fillna(1)

    region_stats = work_df.groupby('region').agg({
        'severity': 'count',
        'accident_score': 'sum',
        'lat': 'mean',
        'lon': 'mean'
    }).reset_index()

    region_stats.rename(columns={
        'severity': 'count',
        'accident_score': 'density_score'
    }, inplace=True)

    max_score = region_stats['density_score'].max()
    min_score = region_stats['density_score'].min()

    if max_score > min_score:
        region_stats['color_norm'] = (region_stats['density_score'] - min_score) / (max_score - min_score)
    elif max_score > 0:
        region_stats['color_norm'] = 1.0
    else:
        region_stats['color_norm'] = 0.0

    return region_stats

def get_geojson_region(df, selected_region=None):
    geojson = load_geojson()
    if geojson is None:
        return None

    map_df = df[(df['lat'].notna()) & (df['lon'].notna())].copy()

    if len(map_df) == 0:
        return geojson

    data_aggregates = get_data_aggregated_by_region(map_df)

    if 'color_norm' not in data_aggregates.columns:
        return geojson

    density_dict = dict(zip(
        data_aggregates['region'],
        data_aggregates['color_norm']
    ))

    for feature in geojson["features"]:
        props = feature.get('properties', {})
        gadm_name = props.get('NAME_1', '')

        density_val = 0.0

        if gadm_name:
            normalized_name = normalize_region_name(gadm_name)
            val = density_dict.get(normalized_name, 0.0)
            density_val = float(val)

        feature['properties']['density'] = density_val

    return geojson

def get_geojson_cluster(df):
    map_df = df[(df['lat'].notna()) & (df['lon'].notna())].copy()

    if len(map_df) == 0:
        return None

    geojson = dlx.dicts_to_geojson([{**c, **dict(tooltip=f"{c['severity']} ({c['accident_type']})")} for c in map_df.to_dict('records')])
    return geojson

def create_road_type_chart(df: DataFrame):
    """Create clean bar chart showing accident frequency by road type with rotated non-overlapping labels"""
    if 'road_type' not in df.columns or df.empty or df['road_type'].isna().all():
        road_type_counts = pd.DataFrame(columns=['road_type', 'count'])
    else:
        road_type_counts = df['road_type'].value_counts().head(8).reset_index()
        road_type_counts.columns = ['road_type', 'count']

    base = alt.Chart(road_type_counts).encode(
        x=alt.X(
            shorthand='road_type:N',
            sort='-y',
            axis=alt.Axis(
                title=None,
                labelAngle=-35,
                labelFontSize=11,
                labelColor='#475569',
                grid=False
            )
        ),
        y=alt.Y(
            shorthand='count:Q',
            axis=alt.Axis(
                title='Accidents',
                titleColor='#64748b',
                grid=True,
                gridColor='#f1f5f9'
            )
        )
    )

    bars = base.mark_bar(
        cornerRadiusTopLeft=4,
        cornerRadiusTopRight=4,
        color='#3b82f6'
    ).encode(
        tooltip=[
            alt.Tooltip('road_type:N', title='Road Type'),
            alt.Tooltip('count:Q', title='Accidents', format=',')
        ]
    )

    text = base.mark_text(
        align='center',
        baseline='bottom',
        dy=-4,
        fontSize=10,
        fontWeight='bold',
        color='#1e293b'
    ).encode(
        text=alt.Text('count:Q', format=',')
    )

    fig = (bars + text).properties(
        width="container",
        height=190
    ).configure_view(
        stroke=None
    )

    return fig

def create_collision_chart(df: DataFrame):
    """Create donut chart for collision type distribution without overlapping text labels"""
    if 'collision_type' not in df.columns or df.empty or df['collision_type'].isna().all():
        collision_counts = pd.DataFrame(columns=['collision_type', 'count', 'percent'])
    else:
        collision_counts = df['collision_type'].value_counts().reset_index()
        collision_counts.columns = ['collision_type', 'count']
        collision_counts['percent'] = collision_counts['count'] / collision_counts['count'].sum()

    chart_colors = ['#3b82f6', '#10b981', '#f59e0b', '#8b5cf6', '#ec4899', '#06b6d4', '#64748b']

    select = alt.selection_point(
        fields=['collision_type'],
        on='pointerdown',
        clear='dblclick',
        empty=True
    )

    base = alt.Chart(collision_counts)

    pie = base.mark_arc(
        innerRadius=48,
        outerRadius=85,
        stroke='#ffffff',
        strokeWidth=2
    ).encode(
        theta=alt.Theta(shorthand="count:Q", stack=True),
        color=alt.Color(
            shorthand="collision_type:N",
            scale=alt.Scale(range=chart_colors),
            legend=alt.Legend(
                title=None,
                orient='right',
                labelFontSize=11,
                labelColor='#475569',
                symbolType='square'
            )
        ),
        opacity=alt.condition(select, alt.value(1), alt.value(0.35)),
        tooltip=[
            alt.Tooltip("collision_type:N", title="Collision Type"),
            alt.Tooltip("count:Q", title="Accidents", format=","),
            alt.Tooltip("percent:Q", title="Share", format=".1%")
        ]
    ).add_params(select)

    total_count = collision_counts['count'].sum() if not collision_counts.empty else 0

    center_text = alt.Chart(pd.DataFrame([{'total': total_count}])).mark_text(
        radius=0,
        fontSize=18,
        fontWeight='bold',
        color='#0f172a',
        text=f"{total_count:,}"
    )

    center_sub = alt.Chart(pd.DataFrame([{'label': 'Total'}])).mark_text(
        radius=0,
        dy=16,
        fontSize=11,
        color='#64748b',
        text='Total Incidents'
    )

    fig = (pie + center_text + center_sub).properties(
        width="container",
        height=190
    ).configure_view(
        stroke=None
    )

    return fig

def create_car_brand_chart(df: DataFrame):
    """Create stacked bar chart showing top 8 car brands by severity with clear rotated labels"""
    if 'car_brand' not in df.columns or df.empty or df['car_brand'].isna().all():
        chart_data = pd.DataFrame(columns=['car_brand', 'severity'])
    else:
        top_brands = df['car_brand'].value_counts().head(8).index.tolist()
        chart_data = df[df['car_brand'].isin(top_brands)].copy() if top_brands else pd.DataFrame(columns=['car_brand', 'severity'])

    severity_order = ['Fatal', 'Serious', 'Slight']
    domain = [s for s in severity_order if s in chart_data['severity'].unique()] if not chart_data.empty else severity_order
    range_colors = [SEVERITY_COLORS.get(s, '#94a3b8') for s in domain]

    base = alt.Chart(chart_data).encode(
        x=alt.X(
            shorthand='car_brand:N',
            sort='-y',
            axis=alt.Axis(title=None, labelAngle=-35, labelFontSize=11, labelColor='#475569', grid=False)
        )
    )

    bars = base.mark_bar(
        cornerRadiusTopLeft=3,
        cornerRadiusTopRight=3
    ).encode(
        y=alt.Y('count():Q', axis=alt.Axis(title='Accidents', titleColor='#64748b', grid=True, gridColor='#f1f5f9')),
        color=alt.Color(
            shorthand='severity:N',
            scale=alt.Scale(domain=domain, range=range_colors),
            legend=alt.Legend(title=None, orient='top', labelFontSize=11, symbolType='square')
        ),
        order=alt.Order('severity:N', sort='ascending'),
        tooltip=[
            alt.Tooltip('car_brand:N', title='Brand'),
            alt.Tooltip('severity:N', title='Severity'),
            alt.Tooltip('count():Q', title='Accidents', format=',')
        ]
    )

    text_total = base.mark_text(dy=-6, fontWeight='bold', fontSize=10, color='#1e293b').encode(
        y=alt.Y('count():Q'),
        text=alt.Text('count():Q', format=',')
    )

    fig = (bars + text_total).properties(
        width="container",
        height=190
    ).configure_view(
        stroke=None
    )

    return fig

def create_sankey_diagram(df: DataFrame):
    """Create clean Sankey diagram showing flow from collision type to severity"""
    if 'collision_type' not in df.columns or 'severity' not in df.columns or df.empty:
        fig = go.Figure()
        fig.update_layout(
            height=210,
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor='white',
            annotations=[{
                'text': 'No Incident Data Selected',
                'xref': 'paper', 'yref': 'paper',
                'showarrow': False,
                'font': {'size': 13, 'color': '#94a3b8'}
            }]
        )
        return fig

    sankey_df = df[df['collision_type'].notna() & df['severity'].notna()].copy()
    if len(sankey_df) == 0:
        fig = go.Figure()
        fig.update_layout(
            height=210,
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor='white',
            annotations=[{
                'text': 'No Matching Flow Records',
                'xref': 'paper', 'yref': 'paper',
                'showarrow': False,
                'font': {'size': 13, 'color': '#94a3b8'}
            }]
        )
        return fig

    collision_types = sankey_df['collision_type'].unique()
    severities = sankey_df['severity'].unique()

    nodes = list(collision_types) + list(severities)
    node_indices = {node: i for i, node in enumerate(nodes)}

    flows = sankey_df.groupby(['collision_type', 'severity']).size().reset_index(name='count')

    source = [node_indices[ct] for ct in flows['collision_type']]
    target = [node_indices[st] for st in flows['severity']]
    value = flows['count'].tolist()

    node_colors = []
    for node in nodes:
        if node in collision_types:
            node_colors.append('#3b82f6')
        else:
            node_colors.append(SEVERITY_COLORS.get(node, '#94a3b8'))

    def hex_to_rgba(hex_color, alpha=0.35):
        hex_color = hex_color.lstrip('#')
        if len(hex_color) == 6:
            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)
            return f"rgba({r}, {g}, {b}, {alpha})"
        return f"rgba(148, 163, 184, {alpha})"

    link_colors = [hex_to_rgba(SEVERITY_COLORS.get(s, '#94a3b8'), 0.35) for s in flows['severity']]

    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=20,
            thickness=16,
            line=dict(color="#ffffff", width=1),
            label=nodes,
            color=node_colors
        ),
        link=dict(
            source=source,
            target=target,
            value=value,
            color=link_colors,
            hovertemplate='%{source.label} → %{target.label}<br>Accidents: %{value:,}<extra></extra>'
        )
    )])

    fig.update_layout(
        height=210,
        margin=dict(l=10, r=10, t=15, b=15),
        font=dict(size=11, color='#1e293b', family='Inter, sans-serif'),
        paper_bgcolor='white'
    )

    return fig
