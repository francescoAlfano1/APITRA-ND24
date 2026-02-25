import sys
import requests

def main():
    # Controlla se è stata passata la data come argomento
    if len(sys.argv) > 1:
        data = sys.argv[1]
    else:
        data = input("Inserisci la data nel formato AAAA-MM: ")

    # Dati fittizi per pubblicazione su GitHub
    guid_azienda = "00000000-0000-0000-0000-000000000000"

    url = f"https://example.com/api/Cartellino/GetTotaliMensili/{data}/{guid_azienda}"
    headers = {
        "token": "FAKE_TOKEN_1234567890"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        print(response.json())
    else:
        print(f"Errore: {response.status_code} - {response.reason}")

    input("Premi Invio per uscire...")

if __name__ == "__main__":
    main()
