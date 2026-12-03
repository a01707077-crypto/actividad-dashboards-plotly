from dash import Dash, dcc, Output, Input
import dash_bootstrap_components as dbc
import plotly.express as px
import pandas as pd

px.defaults.template = 'plotly_white'
px.defaults.height = 550

df = pd.read_csv('attacks.csv', encoding='ISO-8859-1')
df = df.dropna(subset=['Case Number', 'Date'])
df = df.rename(columns={'Case Number': 'caso', 'Date': 'fecha', 'Year': 'anio', 'Type': 'tipo', 'Country': 'pais',
                        'Area': 'area', 'Activity': 'actividad', 'Sex ': 'sexo', 'Age': 'edad',
                        'Fatal (Y/N)': 'fatal', 'Time': 'hora', 'Species ': 'especie'})

df['pais_mapa'] = df['pais'].str.strip().str.title().replace({'Usa': 'United States'})
df['pais'] = df['pais_mapa'].replace({
    'United States': 'Estados Unidos', 'South Africa': 'Sudáfrica', 'Papua New Guinea': 'Papúa Nueva Guinea',
    'New Zealand': 'Nueva Zelanda', 'Brazil': 'Brasil', 'Mexico': 'México', 'Italy': 'Italia',
    'Philippines': 'Filipinas', 'Reunion': 'Reunión', 'New Caledonia': 'Nueva Caledonia', 'Spain': 'España',
    'Egypt': 'Egipto', 'Panama': 'Panamá', 'Japan': 'Japón'
})
df['tipo'] = df['tipo'].replace({
    'Unprovoked': 'No provocado', 'Provoked': 'Provocado', 'Invalid': 'Inválido', 'Questionable': 'Inválido',
    'Sea Disaster': 'Desastre marítimo', 'Boating': 'Embarcación', 'Boat': 'Embarcación', 'Boatomg': 'Embarcación'
})
df['resultado'] = df['fatal'].str.strip().str.upper().map({'Y': 'Fatal', 'N': 'No fatal'})
df['sexo'] = df['sexo'].str.strip()
df['edad'] = pd.to_numeric(df['edad'], errors='coerce')
df['hora_num'] = pd.to_numeric(df['hora'].str.extract(r'^(\d{1,2})h')[0], errors='coerce')
df['mes'] = pd.to_numeric(df['caso'].str.extract(r'^\d{4}\.(\d{2})\.')[0], errors='coerce')
df.loc[~df['mes'].between(1, 12), 'mes'] = None

df['actividad_grupo'] = 'Otra'
for palabra, grupo in {'swim|bath|wad|float|stand': 'Nado y playa', 'fish': 'Pesca',
                       'div|snorkel': 'Buceo', 'surf|board': 'Surf'}.items():
    df.loc[df['actividad'].str.lower().str.contains(palabra, na=False), 'actividad_grupo'] = grupo

etiquetas = {
    'anio': 'Año', 'tipo': 'Tipo de incidente', 'pais': 'País', 'area': 'Estado o región',
    'actividad': 'Actividad', 'actividad_grupo': 'Actividad', 'sexo': 'Sexo', 'edad': 'Edad (años)',
    'resultado': 'Resultado', 'hora_num': 'Hora del día', 'mes_txt': 'Mes', 'ataques': 'Número de ataques',
    'porcentaje': '% de los ataques del país', 'tasa_fatal': '% de ataques fatales', 'grupo': 'Grupo',
    'especie': 'Especie'
}

azul_mono = ['#0F2A3D', '#1C4C6E', '#2B76AB', '#5CA3D6', '#C2DDF0']
complementario = ['#1F547A', '#E27E36']
triadico = ['#3075A6', '#A63075', '#75A630']
analogo = ['#30A69C', '#3092A6', '#3075A6', '#3057A6', '#303AA6']
escala_azul = ['#E7F1F9', '#A5CDE9', '#5CA3D6', '#2B76AB', '#163E5A']
escala_coral = ['#FCEDE9', '#F2B9A6', '#E77A55', '#D64C1F', '#8F3314']
meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']

titulos = {
    '1. Ataques por año': 'Los ataques no fatales llegaron a su récord en 2015 (121), pero los fatales casi nunca pasan de 20 al año',
    '2. Mapa mundial de ataques': 'EE. UU., Australia y Sudáfrica suman el 66% de todos los ataques registrados en el mundo',
    '3. Top 10 países': 'México ocupa el 8.° lugar mundial con 90 ataques registrados',
    '4. Tipo de incidente': 'El 73% de los ataques no fue provocado por la persona; solo el 9% fue provocado',
    '5. ¿Qué tan mortales son los ataques en cada país?': 'México tiene una de las tasas más altas: 54% de sus ataques fueron fatales, contra 9% en EE. UU.',
    '6. Temporada de ataques': 'Los ataques siguen al verano: en EE. UU. el pico es julio (17%) y en Australia y Sudáfrica, enero',
    '7. Hora del ataque': 'Dos de cada tres ataques ocurren entre las 11:00 y las 17:59, cuando hay más gente en el agua',
    '8. Edad de las víctimas': 'Las víctimas son jóvenes: la mediana es de 24 años; en nado y playa baja a 20 y en buceo sube a 31',
    '9. Actividad y resultado': 'Nadar es más peligroso que surfear: el 37% de los ataques a nadadores fue fatal, contra el 13% en surf',
    '10. Mortalidad por década': 'En EE. UU. los ataques fatales bajaron de 24% (1940s) a 1% (2010s); en Sudáfrica volvieron a subir a 19%',
}

descripciones = {
    '1. Ataques por año': '**Gráfica de líneas (esquema complementario).** Muestra los ataques por año de 1900 a 2017, separados en fatales y no fatales. Los no fatales crecieron hasta un récord de 121 en 2015, mientras que los fatales casi nunca pasan de 20 al año. Por eso la proporción de muertes bajó de 59% (1900s) a 8% (2010s): hay más gente en el mar y mejor atención médica.',
    '2. Mapa mundial de ataques': '**Mapa coroplético (esquema secuencial azul).** Colorea cada país según su total de ataques. Estados Unidos (2,228), Australia (1,338) y Sudáfrica (579) suman el 66% del total: tienen costas largas, mucha cultura de playa y buenos registros. Los países vacíos no necesariamente tienen menos ataques, quizá solo se reportan menos.',
    '3. Top 10 países': '**Gráfica de barras horizontales (esquema complementario).** Muestra los 10 países con más ataques. México está en el 8.° lugar con 90, muy cerca de Bahamas y Brasil. Sus estados con más casos son Veracruz (15), Guerrero (13) y Quintana Roo (12). Aun así, Estados Unidos tiene casi 25 veces más registros.',
    '4. Tipo de incidente': '**Gráfica de dona (esquema análogo).** Muestra el tipo de incidente. El 73% de los ataques no fue provocado (la persona solo estaba en el agua), el 9% sí lo fue y otro 9% es inválido porque no se confirmó que fuera un tiburón. Los datos incluyen casos dudosos, así que las cifras son aproximadas.',
    '5. ¿Qué tan mortales son los ataques en cada país?': '**Gráfica de dispersión con rug (esquema secuencial coral).** Cada punto es un país con al menos 30 ataques: cuántos tiene y qué porcentaje fue fatal. La relación es inversa: Estados Unidos (9%) tiene muchos ataques pero pocas muertes, mientras que México (54%) tiene la 5.ª tasa más alta de 19 países. Influyen la atención médica, los guardavidas y que en algunos países solo se reportan los casos graves.',
    '6. Temporada de ataques': '**Gráfica polar (radar) (esquema triádico).** Muestra qué porcentaje de los ataques de cada país ocurre en cada mes. Cada país apunta a su verano: en Estados Unidos el pico es julio (17%) y en Australia y Sudáfrica, del hemisferio sur, es enero (16% y 20%). Los ataques dependen de cuándo la gente va a la playa.',
    '7. Hora del ataque': '**Histograma (esquema complementario).** Muestra los ataques por hora del día. El 67% ocurre entre las 11:00 y las 17:59, cuando hay más gente en el agua. Los ataques nocturnos son pocos pero más peligrosos: el 21% fue fatal, contra el 16% durante el día.',
    '8. Edad de las víctimas': '**Gráfica de violín (esquema análogo).** Muestra la edad de las víctimas según su actividad. La mitad tiene 24 años o menos y el 89% son hombres. En nado y playa la mediana es de 20 años (hay muchos niños y adolescentes), y en buceo (31) y pesca (29) es mayor porque son actividades de adultos.',
    '9. Actividad y resultado': '**Sunburst (esquema análogo).** El anillo interior es la actividad y el exterior el resultado. Surf y nado tienen casi el mismo número de ataques, pero en surf solo el 13% fue fatal y en nado el 37%. El surfista tiene la tabla como barrera; quien nada está más expuesto. La pesca es de bajo riesgo (15%) y el buceo queda en medio (25%).',
    '10. Mortalidad por década': '**Mapa de calor (esquema secuencial coral).** Muestra el porcentaje de ataques fatales por década en los tres países con más registros. Estados Unidos bajó de 24% a 1% y Australia de 28% a 9%, pero Sudáfrica volvió a subir a 19% en la década de 2010. La atención médica rápida es lo que más reduce las muertes, y no ha mejorado igual en todos lados.',
}


def crear_grafica(opcion):
    titulo = titulos[opcion]

    if opcion == '1. Ataques por año':
        por_anio = df[df['anio'].between(1900, 2017)].dropna(subset=['resultado'])
        por_anio = por_anio.groupby(['anio', 'resultado'], as_index=False).size().rename(columns={'size': 'ataques'})
        fig = px.line(por_anio, x='anio', y='ataques', color='resultado',
                      color_discrete_map={'No fatal': complementario[0], 'Fatal': complementario[1]},
                      labels=etiquetas, title=titulo)
        fig.add_annotation(x=2015, y=121, text='Récord: 121 en 2015', showarrow=True, arrowhead=2, ax=-70, ay=-10)

    elif opcion == '2. Mapa mundial de ataques':
        por_pais = df.groupby(['pais', 'pais_mapa'], as_index=False).size().rename(columns={'size': 'ataques'})
        fig = px.choropleth(por_pais, locations='pais_mapa', locationmode='country names', color='ataques',
                            hover_name='pais', color_continuous_scale=escala_azul, range_color=[0, 500],
                            labels=etiquetas, title=titulo)
        fig.update_geos(projection_type='natural earth')

    elif opcion == '3. Top 10 países':
        top_paises = df['pais'].value_counts().head(10).reset_index()
        top_paises.columns = ['pais', 'ataques']
        top_paises['grupo'] = 'Otros países'
        top_paises.loc[top_paises['pais'] == 'México', 'grupo'] = 'México'
        fig = px.bar(top_paises, x='ataques', y='pais', orientation='h', color='grupo', text_auto=True,
                     color_discrete_map={'México': complementario[1], 'Otros países': complementario[0]},
                     labels=etiquetas, title=titulo)
        fig.update_yaxes(categoryorder='total ascending')
        fig.update_layout(showlegend=False)

    elif opcion == '4. Tipo de incidente':
        por_tipo = df['tipo'].value_counts().reset_index()
        por_tipo.columns = ['tipo', 'ataques']
        fig = px.pie(por_tipo, names='tipo', values='ataques', hole=0.45, color_discrete_sequence=analogo,
                     labels=etiquetas, title=titulo)
        fig.update_traces(textinfo='percent+label')

    elif opcion == '5. ¿Qué tan mortales son los ataques en cada país?':
        tasa = df.dropna(subset=['resultado']).groupby('pais', as_index=False).agg(
            ataques=('resultado', 'size'), tasa_fatal=('resultado', lambda s: (s == 'Fatal').mean() * 100))
        tasa = tasa[tasa['ataques'] >= 30]
        fig = px.scatter(tasa, x='ataques', y='tasa_fatal', color='tasa_fatal', hover_name='pais', log_x=True,
                         marginal_x='rug', marginal_y='rug', color_continuous_scale=escala_coral,
                         hover_data={'tasa_fatal': ':.1f'}, labels=etiquetas, title=titulo)
        fig.update_traces(marker=dict(size=13, line=dict(width=1, color='gray')), selector=dict(mode='markers'))
        fig.add_annotation(x=1.9, y=54.4, xref='x', text='México', showarrow=True, arrowhead=2, ax=-50, ay=-30)

    elif opcion == '6. Temporada de ataques':
        estaciones = df[df['pais'].isin(['Estados Unidos', 'Australia', 'Sudáfrica'])].dropna(subset=['mes'])
        estaciones = estaciones.groupby(['pais', 'mes'], as_index=False).size()
        estaciones['porcentaje'] = estaciones['size'] / estaciones.groupby('pais')['size'].transform('sum') * 100
        estaciones['mes_txt'] = estaciones['mes'].astype(int).map(lambda m: meses[m - 1])
        fig = px.line_polar(estaciones, r='porcentaje', theta='mes_txt', color='pais', line_close=True, markers=True,
                            category_orders={'mes_txt': meses}, color_discrete_sequence=triadico,
                            hover_data={'porcentaje': ':.1f'}, labels=etiquetas, title=titulo)
        fig.update_traces(fill='toself', opacity=0.6)

    elif opcion == '7. Hora del ataque':
        fig = px.histogram(df.dropna(subset=['hora_num', 'resultado']), x='hora_num', color='resultado',
                           color_discrete_map={'No fatal': complementario[0], 'Fatal': complementario[1]},
                           labels=etiquetas, title=titulo)
        fig.update_traces(xbins=dict(start=-0.5, end=23.5, size=1))
        fig.update_layout(yaxis_title='Número de ataques', bargap=0.1)

    elif opcion == '8. Edad de las víctimas':
        orden_act = ['Nado y playa', 'Surf', 'Pesca', 'Buceo', 'Otra']
        fig = px.violin(df.dropna(subset=['edad']), x='actividad_grupo', y='edad', color='actividad_grupo', box=True,
                        hover_data=['pais', 'sexo'], category_orders={'actividad_grupo': orden_act},
                        color_discrete_sequence=analogo, labels=etiquetas, title=titulo)
        fig.update_layout(showlegend=False)

    elif opcion == '9. Actividad y resultado':
        anillos = df.dropna(subset=['resultado']).groupby(['actividad_grupo', 'resultado'], as_index=False).size()
        anillos = anillos.rename(columns={'size': 'ataques'})
        fig = px.sunburst(anillos, path=['actividad_grupo', 'resultado'], values='ataques', color='actividad_grupo',
                          color_discrete_sequence=analogo, labels=etiquetas, height=600, title=titulo)
        fig.update_traces(textinfo='label+percent parent')

    elif opcion == '10. Mortalidad por década':
        decadas = df[df['anio'].between(1940, 2019) & df['pais'].isin(['Estados Unidos', 'Australia', 'Sudáfrica'])]
        decadas = decadas.dropna(subset=['resultado'])
        decadas['decada'] = (decadas['anio'] // 10 * 10).astype(int).astype(str) + 's'
        tabla = pd.crosstab(decadas['pais'], decadas['decada'], values=decadas['resultado'] == 'Fatal', aggfunc='mean') * 100
        fig = px.imshow(tabla, text_auto='.0f', aspect='auto', color_continuous_scale=escala_coral,
                        labels=dict(x='Década', y='País', color='% fatal'), title=titulo)

    return fig


app = Dash(__name__, external_stylesheets=[dbc.themes.LUX])
mytitle = dcc.Markdown(children='# Ataques de tiburón en el mundo: ¿dónde, cuándo y qué tan peligrosos son?')
integrantes = dcc.Markdown(children='**Integrantes:** Valentina Marin Chiapa (A01707071) · Arlet Velázquez  \n'
                                    'Datos: [Global Shark Attacks (Kaggle)]'
                                    '(https://www.kaggle.com/datasets/teajay/global-shark-attacks)')
dropdown = dcc.Dropdown(options=list(titulos.keys()), value='1. Ataques por año', clearable=False)
subtitulo = dcc.Markdown(children='')
mygraph = dcc.Graph(figure={})
descripcion = dcc.Markdown(children='')

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([mytitle, integrantes], width=12)
    ]),
    dbc.Row([
        dbc.Col([dropdown], width=6)
    ], justify='center'),
    dbc.Row([
        dbc.Col([subtitulo], width=12)
    ]),
    dbc.Row([
        dbc.Col([mygraph], width=12)
    ]),
    dbc.Row([
        dbc.Col([descripcion], width=10)
    ], justify='center'),
], fluid=True)


@app.callback(
    Output(mygraph, 'figure'),
    Output(subtitulo, 'children'),
    Output(descripcion, 'children'),
    Input(dropdown, 'value')
)
def update_graph(opcion):
    return crear_grafica(opcion), '### ' + opcion, descripciones[opcion]


if __name__ == '__main__':
    app.run(debug=True, port=8050)
