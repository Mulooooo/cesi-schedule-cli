from cliHandler import *
from cookiesTools import *
from jsonFetcher import *
from outputRender import *
import requests
from datetime import date, timedelta

API_BASE = "https://ent.cesi.fr/api/seance"
def APIURL(mode, N_SEANCES = 5, START_DATE = date(2025, 11, 3), END_DATE = date(2025, 11, 6)):
    if mode == "next":
        return f"{API_BASE}/prochaines?nombreSeances={N_SEANCES}"
    elif mode == "days":
        return f"{API_BASE}/all?start={START_DATE}&end={END_DATE}"
    else :
        print("Mode invalide.")


if __name__ == "__main__":
    args = parse_args()

    cookies = load_cookies(args.cookies)

    if cookies is None:
        password = obtain_password(args)
        cookies = {c['name']: c['value'] for c in cookieScrapper(args.user, password)}
        save_cookies(cookies, args.cookies)

    session = requests.Session()
    session.cookies.update(cookies)

    for attempt in range(1, args.retries + 1):
        try:
            response = session.get(APIURL(args.mode, args.count, args.start, args.end))
            if response.status_code == 401:
                password = obtain_password(args)
                print(f"Tentative {attempt}: 401 détecté, régénération des cookies...")
                cookies = {c['name']: c['value'] for c in cookieScrapper()}
                save_cookies(cookies)
                session.cookies.update(cookies)
                continue 
            data = response.json()
            afficher_evenements(data)
            break
        except (requests.exceptions.JSONDecodeError, ValueError):
            print(f"Tentative {attempt}: réponse non JSON, régénération des cookies...")
            password = obtain_password(args)
            cookies = {c['name']: c['value'] for c in cookieScrapper()}
            save_cookies(cookies)
            session.cookies.update(cookies)
            time.sleep(1)
        except requests.RequestException as e:
            print(f"Tentative {attempt}: erreur HTTP {e}, réessai dans 1s...")
            time.sleep(1)
    else:
        print("Échec après plusieurs tentatives, impossible d'obtenir des données valides.")