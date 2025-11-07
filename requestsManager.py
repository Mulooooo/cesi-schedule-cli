def get_valid_response(session, url):
    try:
        response = session.get(url)
        if response.status_code == 401:
            cookies = {c['name']: c['value'] for c in getCookies()}
            save_cookies(cookies)
            session.cookies.update(cookies)
            response = session.get(url)
        response.raise_for_status()
        data = response.json()
        return data
    except (requests.exceptions.JSONDecodeError, ValueError):
        print("Erreur : réponse non JSON, récupération de nouveaux cookies...")
        cookies = {c['name']: c['value'] for c in getCookies()}
        save_cookies(cookies)
        session.cookies.update(cookies)
        response = session.get(url)
        try:
            data = response.json()
            return data
        except (requests.exceptions.JSONDecodeError, ValueError):
            print("Erreur persistante : impossible de décoder le JSON")
            return None
    except requests.RequestException as e:
        print(f"Erreur HTTP : {e}")
        return None