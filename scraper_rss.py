import requests, json, re
from datetime import datetime
print("KAZI Robot V3...")
jobs = []
def ajouter(titre, entreprise, ville, lien, source):
    titre = re.sub(r'\s+', ' ', titre).strip()
    if len(titre) < 8:
        return
    if any(j['titre'] == titre for j in jobs):
        return
    jobs.append({"titre": titre, "entreprise": entreprise, "type": "plein", "salaire": "A discuter - Voir offre originale", "ville": ville, "emailEntreprise": None, "whatsapp": None, "verifie": False, "estScrape": True, "source": f"Auto - {source} - {datetime.now().strftime('%Y-%m-%d')}", "lien": lien, "img": "https://images.unsplash.com/photo-1521791136064-7986c2920216?w=800&q=80", "desc": "Job RDC trouve AUTOMATIQUEMENT par le robot KAZI. A verifier."})
try:
    print("ReliefWeb API sans filtre...")
    url = "https://api.reliefweb.int/v1/jobs?appname=kazi-rdc&limit=100&fields[include][]=title&fields[include][]=url&fields[include][]=organization&fields[include][]=city&fields[include][]=country"
    r = requests.get(url, timeout=30, headers={"User-Agent": "KAZI-RDC-Bot/1.0"})
    print("Code API:", r.status_code)
    data = r.json()
    total = len(data.get("data", []))
    print(f"Total recu de API: {total}")
    for item in data.get("data", []):
        f = item.get("fields", {})
        pays = str(f.get("country", []))
        if "Congo" not in pays:
            continue
        titre = f.get("title", "")
        lien = f.get("url", "")
        orgs = f.get("organization", [])
        entreprise = orgs[0].get("name", "ONG - RDC") if orgs else "ONG - RDC"
        villes = f.get("city", [])
        ville = villes[0].get("name", "Goma") if villes else "Goma"
        ajouter(titre, entreprise, ville, lien, "ReliefWeb API V3")
    print(f"RDC filtre : {len(jobs)} jobs")
except Exception as e:
    print(f"Erreur : {e}")
print(f"TOTAL : {len(jobs)} jobs")
with open("jobs_scrapes.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)
