import requests, json, re
from datetime import datetime
print("KAZI Robot V4...")
jobs = []
def ajouter(titre, entreprise, ville, lien, source):
    titre = re.sub(r'\s+', ' ', titre).strip()
    if len(titre) < 8:
        return
    if any(j['titre'] == titre for j in jobs):
        return
    jobs.append({"titre": titre, "entreprise": entreprise, "type": "plein", "salaire": "A discuter - Voir offre originale", "ville": ville, "emailEntreprise": None, "whatsapp": None, "verifie": False, "estScrape": True, "source": f"Auto - {source} - {datetime.now().strftime('%Y-%m-%d')}", "lien": lien, "img": "https://images.unsplash.com/photo-1521791136064-7986c2920216?w=800&q=80", "desc": "Job RDC trouve AUTOMATIQUEMENT par le robot KAZI. A verifier."})
try:
    url = "https://api.reliefweb.int/v1/jobs?appname=kazi-rdc&limit=100"
    r = requests.get(url, timeout=30, headers={"User-Agent": "KAZI-RDC-Bot/1.0"})
    print("Code API:", r.status_code)
    data = r.json()
    print(f"Total recu: {len(data.get('data', []))}")
    for item in data.get("data", []):
        f = item.get("fields", {})
        # On prend TOUT, on ne filtre plus par pays dans le code
        titre = f.get("title", "")
        lien = f.get("url", "")
        orgs = f.get("organization", [])
        entreprise = orgs[0].get("name", "ONG - RDC") if orgs else "ONG - RDC"
        villes = f.get("city", [])
        ville = villes[0].get("name", "Goma") if villes else "Goma"
        ajouter(titre, entreprise, ville, lien, "ReliefWeb API V4")
    print(f"TOTAL: {len(jobs)} jobs")
except Exception as e:
    print(f"Erreur: {e}")
with open("jobs_scrapes.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)
