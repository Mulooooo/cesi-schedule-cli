def jsonFetch(url: str):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Erreur lors du téléchargement du JSON : {e}")
        return None

