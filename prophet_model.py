""" 
Fecha: 15 de Mayo de 2025
Autor: Carlos A. Palacio A.

Propght_model crea una clase Prophte para crear un modelo de prediccion de recargas
para un productio y paquete especifico.
"""
# Librerias necesarias para la clase Periods
import calendar
from datetime import date, timedelta
from prophet import Prophet

# Librerias necesarias para la clase ModelForecast
import pandas as pd
import matplotlib.pyplot as plt

class Periods():
    """
    Clase para calcular periodos de predicción en modelos de series temporales.

    Esta clase permite obtener tanto el total de días del mes actual como
    los días restantes a partir de la fecha actual, lo cual puede ser útil
    para definir el horizonte de predicción en modelos de tipo forecast.
    """

    def __init__(self):
        """
        Inicializa la clase estableciendo la fecha actual del sistema.
        """
        self.today = date.today()
        self.yesterday = date.today() - timedelta(days=1)
        self.mensual_days = calendar.monthrange(self.today.year, self.today.month)[1]
        self.mensual_rest_days = calendar.monthrange(self.today.year, self.today.month)[1]\
                                - self.yesterday.day

        self.initial_day = self.today.replace(day=1).strftime('%Y-%m-%d')
        self.finialy_day = self.today.replace(day=calendar.monthrange(self.today.year, self.today.month)[1]).strftime('%Y-%m-%d')

class ModelForecast():
    """
    Clase para crear un modelo de pronóstico de series temporales usando Prophet,
    filtrando previamente la información de denominaciones según producto y paquete.

    Parámetros
    ----------
    producto : str, opcional
        Nombre del producto a filtrar. Si se establece como 'all', no se aplica filtro por producto.
        Valor por defecto: 'all'.

    paquete : str, opcional
        Nombre del paquete a filtrar. Si se establece como 'all', no se aplica filtro por paquete.
        Valor por defecto: 'all'.

    periodo : int, opcional
        Número de días hacia adelante que se desea pronosticar.
        Valor por defecto: 30.

    Atributos
    ---------
    model : Prophet
        Instancia del modelo Prophet para realizar el pronóstico.

    producto : str
        Valor del producto usado para filtrar la información.

    paquete : str
        Valor del paquete usado para filtrar la información.

    periodo : int
        Número de días a proyectar en el pronóstico.

    file_denomination : pandas.DataFrame
        Subconjunto filtrado del archivo 'denominacion_ofertas.csv', 
        según los filtros especificados.

    Notas
    -----
    El archivo 'denominacion_ofertas.csv' debe estar en el mismo directorio 
    desde el cual se ejecuta el script. La primera línea del archivo no debe 
    ontener encabezados, ya que estos se asignan manualmente.
    """
    def __init__(self, producto='all', paquete='all', periodo=30):
        # Inicializamos el modelo
        self.model = Prophet(daily_seasonality=True, yearly_seasonality=False,
                             weekly_seasonality=True, seasonality_mode='additive',
                             interval_width=0.95, changepoint_range=0.9)
        # Inicializamos el producto
        self.producto = producto
        # Inicializamos el paqute a proyectar
        self.paquete = paquete
        # Inicializamos el periodo
        self.periodo = periodo

        # Leer el archivo de denominaciones
        col_names = ['rgu', 'nombre_comercial', 'producto', 'paquete','precio']
        denominations = pd.read_csv('denominacion_ofertas.csv', names=col_names)

        if (producto != 'all') and (paquete != 'all'):
            # Filtrar por ambos
            condition1 = denominations['producto'] == producto
            condition2 = denominations['paquete'] == paquete
            denominations = denominations[condition1 & condition2]

        elif (producto != 'all') and (paquete == 'all'):
            # Solo filtrar por producto
            condition1 = denominations['producto'] == producto
            denominations = denominations[condition1]

        elif (producto == 'all') and (paquete != 'all'):
            # Solo filtrar por paquete
            condition2 = denominations['paquete'] == paquete
            denominations = denominations[condition2]

        self.file_denomination = denominations
        print('Se creo un modelo con para la siguiente denominaciones establecidas')
        print(denominations[['producto', 'paquete', 'precio']])

    def processing_data(self, df):
        """
        Limpia y transforma un DataFrame de recargas para su uso en un modelo de predicción.

        Este método:
        - Elimina registros con valores nulos en la columna 'nombre_oferta'.
        - Homogeneiza los nombres de las ofertas eliminando sufijos como ' DS'.
        - Cruza el DataFrame con las denominaciones cargadas al inicializar la clase.
        - Filtra las columnas relevantes para el modelo ('fecha' y 'recargas').
        - Renombra las columnas a los nombres esperados por Prophet ('ds' y 'y').

        Parámetros
        ----------
        df : pandas.DataFrame
            DataFrame original que contiene información de recargas con columnas como 'fecha',
            'nombre_oferta' y 'recargas'.

        Retorna
        -------
        df_procesed : pandas.DataFrame
            DataFrame procesado, con las columnas 'ds' (fecha) y 'y' (valor a predecir),
            listo para ser utilizado en un modelo Prophet.
        """

        # Eliminamos valores nulos
        if df['nombre_oferta'].isna().any():
            df.dropna(subset=['nombre_oferta'], inplace=True)

        # Homogenisamos el nombres de ofertas de recargas
        df['nombre_oferta'] = df['nombre_oferta'].str.replace(' DS','')

        df = pd.merge(df, self.file_denomination, how='inner',
                      left_on='nombre_oferta', right_on='rgu')

        df = df[['fecha', 'recargas']]

        #Establecemos el nombre de variables para el entrenamiento
        rename_columns = {'fecha':'ds', 'recargas':'y'}
        df_procesed = df.rename(columns=rename_columns)

        df_procesed = df_procesed.groupby('ds').sum().reset_index()
        return df_procesed

    def fit_model(self, df):
        """
        Entrena el modelo Prophet con un DataFrame procesado y genera una proyección a futuro.

        Este método:
        - Ajusta el modelo Prophet con los datos históricos proporcionados.

        Parámetros
        ----------
        df : pandas.DataFrame
            DataFrame con las columnas 'ds' (fecha) y 'y' (variable a predecir),
            preparado previamente con el método `processing_data`.

        Retorna
        -------
        forecast : pandas.DataFrame
            DataFrame con las predicciones del modelo, incluyendo:
            - columnas como 'ds', 'yhat', 'yhat_lower', 'yhat_upper',
            que representan la predicción y sus intervalos de confianza.
        """
        # Entrenamos el modelo
        return self.model.fit(df)
        #future = self.model.make_future_dataframe(periods=self.periodo)
        #forecast = self.model.predict(future)
        #return forecast

    def static_forecast(self, periodo, range_date_predict):
        """
        Preedice el numero de recargas por dia del mes actual
        """
        future = self.model.make_future_dataframe(periodo)
        forecast = self.model.predict(future)
        forecast = forecast[forecast['ds'] >= range_date_predict]
        return forecast
    
    def dinamic_forecast(self, periodo, range_date_predict):
        """
        Predice el numero de recargar de manera dinamica 
        """
        future = self.model.make_future_dataframe(periodo)
        forecast = self.model.predict(future)
        forecast = forecast[forecast['ds'] >= range_date_predict]
        return forecast
    
    def plot_static_forecast(self, forecast):
        """
        Crea una serie de tiempo con los datos predichos por el modelo
        """

        forecast = forecast[['ds','yhat_lower','yhat_upper', 'yhat']]

        forecast['ds'] = pd.to_datetime(forecast['ds'])
        forecast['ds'] = forecast['ds'].dt.strftime('%b-%d (%a)')
        forecast.set_index('ds', inplace=True)

        plt.figure(figsize=(18, 6))

        plt.plot(forecast.index, forecast['yhat'], label='Predicciones Recargas',
                 color='mediumturquoise')

        # Graficar los puntos (previsiones)
        plt.scatter(forecast.index, forecast['yhat'], color='mediumturquoise', marker='o')

        # Dibujar el intervalo de confianza (95%)
        plt.fill_between(forecast.index, forecast['yhat_lower'], forecast['yhat_upper'],
                         color='lightcyan', alpha=0.6, label='Intervalo de Confianza (95%)')

        # Agregar el valor encima de cada punto
        for x, y in zip(forecast.index, forecast['yhat']):
            plt.text(x, y, '{:,.0f}'.format(y), ha='center', va='bottom',
                     fontsize=10.5, color='black')

        plt.title(label='Proyeccción de recargas (Modelo Estático)',size = 'xx-large', 
                  fontname="Arial", fontweight="bold")
        plt.xlabel('Fecha')

        plt.ylabel('Cantidad')
        plt.legend(loc='lower center', bbox_to_anchor=(0.5,-0.45))
        plt.grid(False)

        # Configurar el eje x para mostrar todas las fechas
        plt.xticks(rotation=60)  # Rotar las etiquetas del eje x para una mejor legibilidad

        # Mostrar la gráfica
        plt.show()

    def plot_dinamic_forcast(self, static_forecast, dinamic_forecast, df):
        """
        Crea una serie de tiempo con los datos predichos por el modelo
        """

        forecast1 = static_forecast[['ds', 'yhat_lower','yhat_upper', 'yhat']]
        forecast1['ds'] = pd.to_datetime(forecast1['ds'], format="%Y-%m-%d")
        forecast1['ds'] = forecast1['ds'].dt.strftime('%b-%d (%a)')

        forecast1.set_index('ds', inplace = True)

        forecast2 = dinamic_forecast[['ds', 'yhat']]

        forecast2 = pd.concat([df,forecast2])


        forecast2['ds'] = pd.to_datetime(forecast2['ds'], format="%Y-%m-%d")
        forecast2['ds'] = forecast2['ds'].dt.strftime('%b-%d (%a)')

        forecast2.set_index('ds', inplace=True)

        plt.subplots(figsize=(18,8))
        plt.title('Proyeccción de recargas (Modelo Dinámico)')

        #Capa del modelo estatico
        plt.plot(forecast1.index, forecast1['yhat'], linestyle='--', label='Forecast Estatico')
        plt.scatter(forecast1.index, forecast1['yhat'], marker= 'o')
        plt.fill_between(forecast1.index, forecast1['yhat_lower'], forecast1['yhat_upper'],
                         color='lightcyan', alpha=0.6 ,label ='Intervalo de confianza' )


        #Capa de recargas 
        plt.plot(forecast2.index, forecast2['y'], color='orange', label = 'Recargas')


        #Capa de recargas predichas
        plt.plot(forecast2.index, forecast2['yhat'], color='purple', label='Prediccion ajustada')

        # Agregar valor a los puntos
        for x,y in zip(forecast2.index, forecast2['yhat']):
            plt.text(x,y, s=f'{y:,.0f}')

        plt.xticks(rotation=60)
        plt.xlabel('Fecha')
        plt.ylabel('Cantidad')
        plt.show()
