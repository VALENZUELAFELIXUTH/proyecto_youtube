from googleapiclient.discovery import build

# Reemplaza con tu API Key
API_KEY = 'AIzaSyCKnNbvbA8VAxnvxX3hfo_vZFrhWCr3Qro'

# Crear servicio YouTube
youtube = build('youtube', 'v3', developerKey=API_KEY)

# Buscar videos de "Django tutorial"
request = youtube.search().list(
    q='Django tutorial',
    part='snippet',
    type='video',
    maxResults=5
)

response = request.execute()

# Mostrar resultados
for item in response['items']:
    print(f"✅ {item['snippet']['title']}")

print("\n🎉 ¡API Key funciona correctamente!")