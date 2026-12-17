import requests, json, re, xml.etree.ElementTree as ET
from datetime import datetime
print("🤖 KAZI Robot Auto - RSS RDC...")
jobs = []
def ajouter(titre, entreprise, ville, lien, source):
    titre = re.sub(r'\s+', ' ', titre).strip()
    if len(titre) < 8: return
    if any(j['titre']==titre for j in jobs): return
    jobs.append({"titre": titre, "entreprise": entreprise, "type": "plein", "salaire": "À discuter - Voir offre originale", "ville": ville, "emailEntreprise": None, "whatsapp": None, "verifie": False, "estScrape": True, "source": f"Auto - {source} - {datetime.now().strftime('%Y-%m-%d')}", "lien": lien, "img": "https://images.unsplash.com/photo-1521791136064-7986c2920216?w=800&q=80", "desc": "Job RDC trouvé AUTOMATIQUEMENT par le robot KAZI. À vérifier."})
try:
    print("🔍 ReliefWeb RSS RDC...")
    r = requests.get("https://reliefweb.int/jobs/rss.xml?country=51", timeout=30, headers={"User-Agent": "KAZI-RDC-Bot/1.0"})
    print("Code RSS:", r.status_code, "Longueur:", len(r.text))
    root = ET.fromstring(r.content)
    for item in root.findall(".//item"):
        titre = item.findtext("title", "")
        lien = item.findtext("link", "")
        desc = item.findtext("description", "") or ""
        texte = titre + " " + desc
        ville = "Goma"
        if "Kinshasa" in texte: ville = "Kinshasa"
        elif "Lubumbashi" in texte: ville = "Lubumbashi"
        elif "Bukavu" in texte: ville = "Bukavu"
        elif "Kisangani" in texte: ville = "Kisangani"
        entreprise = "ONG - RDC"
        if " - " in titre:
            entreprise = titre.split(" - ")[-1][:60]
        ajouter(titre, entreprise, ville, lien, "ReliefWeb RSS RDC")
    print(f"✅ ReliefWeb RSS : {len(jobs)} jobs")
except Exception as e:
    print(f"❌ RSS ReliefWeb : {e}")
print(f"\n🎉 TOTAL AUTO : {len(jobs)} jobs")
with open("jobs_scrapes.json", "w", encoding="utf-8") as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)
print("💾 Sauvegardé jobs_scrapes.json")
