import argparse
import getpass
import sys
from datetime import datetime

DEFAULT_COOKIE_FILE = "cookies.json"
DEFAULT_MAX_RETRIES = 3
DEFAULT_COUNT = 3

def parse_args():
    parser = argparse.ArgumentParser(
        description="Outil CLI pour récupérer l'emploi du temps de CESI.'"
    )

    parser.add_argument(
        "-u", "--user",
        required=True,
        help="Nom d'utilisateur (obligatoire)"
    )
    parser.add_argument(
        "-p", "--password",
        required=False,
        help="Mot de passe"
    )

    # mode : next (par défaut) ou days
    parser.add_argument(
        "-m", "--mode",
        choices=("next", "days"),
        default="next",
        help="Mode d'opération : 'next' (par défaut) pour les prochaines séances, ou 'days' pour une plage de dates"
    )

    # options pour next
    parser.add_argument(
        "-c", "--count",
        type=int,
        default=DEFAULT_COUNT,
        help=f"Nombre d'éléments à récupérer en mode 'next' (défaut : {DEFAULT_COUNT})"
    )

    # options pour days
    parser.add_argument(
        "--start",
        metavar="START",
        help="Date de début (format YYYY-MM-DD) — requis en mode 'days'"
    )
    parser.add_argument(
        "--end",
        metavar="END",
        help="Date de fin (format YYYY-MM-DD) — requis en mode 'days'"
    )

    # autres options
    parser.add_argument(
        "-C", "--cookies",
        default=DEFAULT_COOKIE_FILE,
        help=f"Fichier JSON contenant les cookies (défaut : {DEFAULT_COOKIE_FILE})"
    )
    parser.add_argument(
        "-r", "--retries",
        type=int,
        default=DEFAULT_MAX_RETRIES,
        help=f"Nombre maximum de tentatives en cas d'erreur (défaut : {DEFAULT_MAX_RETRIES})"
    )

    args = parser.parse_args()
    validate_args(args, parser)
    return args

def obtain_password(args):
    if args.password:
        return args.password
    return getpass.getpass(prompt="Mot de passe : ")

def validate_args(args, parser):
    if not args.user.strip():
        parser.error("Le nom d'utilisateur doit être non vide.")

    if args.mode == "days":
        if not args.start or not args.end:
            parser.error("En mode 'days', --start et --end sont obligatoires.")
        try:
            start_dt = datetime.strptime(args.start, "%Y-%m-%d")
            end_dt = datetime.strptime(args.end, "%Y-%m-%d")
        except ValueError:
            parser.error("Format de date invalide. Utilisez YYYY-MM-DD pour --start et --end.")
        if start_dt > end_dt:
            parser.error("La date de début (--start) doit être antérieure ou égale à la date de fin (--end).")
    else:
        if args.count <= 0:
            parser.error("--count doit être un entier strictement positif en mode 'next'.")

    if args.retries < 0:
        parser.error("--retries doit être >= 0")

def main():
    print(f"  user: {args.user}")
    print(f"  mdp: {password}")
    print(f"  cookies: {args.cookies}")
    print(f"  retries: {args.retries}")
    if args.mode == "next":
        print("  mode: next")
        print(f"  count: {args.count}")
    else:
        print("  mode: days")
        print(f"  start: {args.start}")
        print(f"  end: {args.end}")

if __name__ == "__main__":
    main()