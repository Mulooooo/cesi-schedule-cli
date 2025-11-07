def afficher_evenements(data):
    if not data:
        print("Aucune donnée à afficher.")
        return

    for event in data:
        titre = event.get("title", "Sans titre")
        debut = event.get("start")
        fin = event.get("end")
        salle = ", ".join([s["nomSalle"] for s in event.get("salles", [])]) or "Non spécifiée"
        intervenants = ", ".join(
            [f"{i['prenom']} {i['nom']}" for i in (event.get("intervenants") or [])]
        ) or "Aucun"

        try:
            debut_fmt = datetime.fromisoformat(debut.replace("+01", "+01:00")).strftime("%d/%m/%Y %H:%M")
            fin_fmt = datetime.fromisoformat(fin.replace("+01", "+01:00")).strftime("%H:%M")
        except Exception:
            debut_fmt, fin_fmt = debut, fin

        print(f"--- {titre} ---")
        print(f"  Date : {debut_fmt} - {fin_fmt}")
        print(f"  Salle : {salle}")
        print(f"  Intervenant(s) : {intervenants}")
        print()