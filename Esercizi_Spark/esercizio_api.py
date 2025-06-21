from ctypes import Structure
import pyspark
import requests
import json
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("prova_api").getOrCreate()
from pyspark.sql import functions as sf
from pyspark.sql.types import StructType,StructField, StringType, IntegerType

response = requests.get('https://randomuser.me/api/')
dati = response.json()
''' print(response.status_code) '''
if response.status_code == 200:
  print("richiesta andata a buon fine, code: 200")
elif response.status_code == 404:
  print('richiesta fallita, status code: 404')
else: ("non ho idea di quale sia il problema chiedi aiuto ad un adulto responsabile ;)")

dati_utente = dati['results']
lista_dati = []


for x in dati_utente[:3]:
    lista_dati.append(x['name']['first'])
    lista_dati.append(x['name']['last'])
    lista_dati.append(x['gender'])
    lista_dati.append(x['email'])
    lista_dati.append(x['dob']['date'])
    lista_dati.append(x['cell'])
    lista_dati.append(x['registered']['date'])

dati_elaborati = [(lista_dati[0],lista_dati[1],lista_dati[2],lista_dati[3],lista_dati[4],lista_dati[5],lista_dati[6])
  ]

schema = StructType([\
    StructField("Nome", StringType(), True),\
    StructField("Cognome", StringType(), True),\
    StructField("Sesso", StringType(), True),\
    StructField("Email", StringType(), True),\
    StructField("Data_di_Nascita", StringType(), True),\
    StructField("Telefono", StringType(), True),\
    StructField("Data_di_Registrazione", StringType(), True)
])

df = spark.createDataFrame(data=dati_elaborati, schema=schema)
df.printSchema()
df.show(truncate=False)
 