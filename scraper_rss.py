import requests, json, re
from datetime import datetime
print("🤖 KAZI Robot Auto V2 - API ReliefWeb...")
jobs = []
def ajouter(titre, entreprise, ville, lien, source):
    titre = re.sub(r'\s+', ' ', titre).strip()
    if len(titre) < 8: return
    if any(j['titre']==titre for j in jobs): return
    jobs.append({"titre": titre, "entreprise": entreprise, "type": "plein", "salaire": "À discuter - Voir offre originale", "ville": ville, "emailEntreprise": None, "whatsapp": None, "verifie": False, "estScrape": True, "source": f"Auto - {source} - {datetime.now().strftime('%Y-%m-%d')}", "lien": lien, "img": "https://images.unsplash.com/photo-1521791136064-7986c2920216?w=800&q=80", "desc": "Job RDC trouvé AUTOMATIQUEMENT par le robot KAZI. À vérifier."})
try:
    print("🔍 ReliefWeb API...")
    url = "https://api.reliefweb.int/v1/jobs?appname=kazi-rdc&limit=100&filter[field]=country&filter[value]=Democratic Republic of the Congo&fields[include][]=title&fields[include][]=url&fields[include][]=organization&fields[include][]=city"
    r = requests.get(url, timeout=30, headers={"User-Agent": "KAZI-RDC-Bot/1.0"})
    print("Code API:", r.status_code)
    data = r.json()
    for item in data.get("data", []):
        f = item.get("fields", {})
        titre = f.get("title", "")
        lien = f.get("url", "")
        orgs = f.get("organization", [])
        entreprise = orgs[0].get("name", "ONG - RDC") if orgs else "ONG - RDC"
        villes = f.get("city", [])
        ville = villes[0].get("name", "Goma") if villes else "Goma"
        if "Kinshasa" in str(villes): ville = "Kinshasa"
        elif "Lubumbashi" in str(villes): ville = "Lubumbashi"
        elif "Bukavu" in str(villes): ville = "Bukavu"
        ajouter(titre, entreprise, ville, lien, "ReliefWeb API")
    print(f"✅ ReliefWeb API : {len(jobs)} jobs")
except Exception as e:
    print(f"❌ API : {e}")
print(f"\n🎉 TOTAL : {len(jobs)} jobs")
with open("jobs_scrapes.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)
print("💾 Sauvegardé")
