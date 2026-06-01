# QUICK START — Cowork + GitHub + Carrousel

## ✅ Vérification pre-connexion

### 1. Claude Desktop
- [ ] Claude Desktop ouvert
- [ ] Paramètres → Connecteurs → **GitHub connecté** ✓

### 2. Repo GitHub
- [ ] Repo : `https://github.com/WeAreReForm/kit_reform_carrousel`
- [ ] Vous avez accès en lecture ✓

### 3. Dossier local
- [ ] `/Users/chrche/Desktop/Projets/Claude/Claude-Cowork` existe
- [ ] Les fichiers `CLAUDE.md` et `AGENTS.md` y sont placés ✓

---

## 🔗 **Configuration GitHub — Étapes**

### Étape 1 : Vérifier le connecteur GitHub
```
Claude Desktop → Paramètres (⚙️) → Connecteurs
  ↓
  Cherchez "GitHub"
  ↓
  État : "Connecté" ✓
```

Si **non connecté**, cliquez **"Connecter"** et authentifiez-vous avec votre compte GitHub.

---

### Étape 2 : Tester l'accès au repo

Posez à Cowork :
```
"Peux-tu accéder au repo WeAreReForm/kit_reform_carrousel 
et me lire le fichier INSTRUCTIONS.md ?"
```

**Réponse attendue** :
- Cowork accède au repo via GitHub
- Cowork affiche l'intégralité de `INSTRUCTIONS.md`

Si ça marche → **Connexion réussie** ✅

---

### Étape 3 : Placer les fichiers de config

Copiez dans `/Users/chrche/Desktop/Projets/Claude/Claude-Cowork/` :
- `CLAUDE.md` (descriptif principal)
- `AGENTS.md` (capacités détaillées)
- Ce fichier `QUICK_START.md`

```bash
cp CLAUDE.md /Users/chrche/Desktop/Projets/Claude/Claude-Cowork/
cp AGENTS.md /Users/chrche/Desktop/Projets/Claude/Claude-Cowork/
cp QUICK_START.md /Users/chrche/Desktop/Projets/Claude/Claude-Cowork/
```

---

## 🎯 **Cas d'usage — Exemples concrets**

### Cas 1 : Créer un carrousel

```
Vous : "Crée un carrousel sur la pédagogie IA"

Cowork va :
1. Lire INSTRUCTIONS.md depuis GitHub
2. Découper votre contenu en 7-10 slides
3. Générer un fichier Python
4. Exécuter le script → PDF
5. Vous rendre le PDF
```

### Cas 2 : Vérifier la charte

```
Vous : "Le carrousel respecte-t-il la charte réForm ?"

Cowork va :
1. Consulter INSTRUCTIONS.md (GitHub)
2. Vérifier : typographie ✓, alternance dark/light ✓, pas de couleurs ✗
3. Vous dire ce qui est OK ou pas
```

### Cas 3 : Modifier un exemple

```
Vous : "Adapte exemple_vieilles_casseroles.py pour mon nouveau sujet"

Cowork va :
1. Lire l'exemple depuis GitHub
2. Copier la structure
3. Adapter le contenu
4. Vous montrer le nouveau fichier
```

---

## 📋 **Checklist de vérification**

Avant de lancer Cowork sur un carrousel :

- [ ] GitHub connecté dans Claude Desktop
- [ ] Cowork peut lire INSTRUCTIONS.md depuis le repo
- [ ] CLAUDE.md et AGENTS.md sont dans le dossier Cowork local
- [ ] Vous avez le post prêt (Notion ou texte copié)

---

## ⚠️ **Règles à respecter (IMPORTANTES)**

1. **Ne pas modifier `carrousel_engine.py`**  
   → C'est le moteur. Tout y est verrouillé.

2. **L'intro LinkedIn est TOUJOURS écrite par vous**  
   → Ne demandez jamais à Cowork de la proposer.

3. **Cowork ne publie JAMAIS tout seul**  
   → Seulement vous cliquez "Publier".

4. **Pas de password saisi par Cowork**  
   → Vous restez connecté sur LinkedIn.

---

## 🚀 **Lancer votre premier carrousel**

```bash
# Terminal dans /Users/chrche/Desktop/Projets/Claude/kit_reform_carrousel/

# 1. Installer les dépendances (une fois)
pip install playwright pypdfium2 pillow
playwright install chromium

# 2. Copier un exemple
cp exemple_vieilles_casseroles.py carrousel_mon_premier_test.py

# 3. Éditer le contenu (si besoin manual)
# nano carrousel_mon_premier_test.py

# 4. Générer le PDF
python3 carrousel_mon_premier_test.py

# 5. PDF créé : carrousel_mon_premier_test.pdf
```

---

## 🔄 **Workflow de publication (si demandé)**

```
Vous                              Cowork
────────────────────────────────────────────
"Créer carrousel X"        →     Lit GitHub, crée PDF
                           ←     "Carrousel prêt"
"Publier sur LinkedIn ?"   →     "Quel texte d'intro ?"
[fournit le texte]         →     Prépare le post
                           ←     "Prêt — à toi de publier"
[ouvre LinkedIn, rellit]   →     (Cowork attend)
[clique "Publier"]         →     (Cowork confirme)
                           ←     "Publié ✓"
```

---

## 🆘 **Dépannage**

### Cowork ne voit pas le repo GitHub
- [ ] GitHub connecté dans Claude Desktop ? (Paramètres → Connecteurs)
- [ ] Vous avez accès en lecture au repo ?
- [ ] Essayez : "Lis le repo WeAreReForm/kit_reform_carrousel"

### Erreur à l'exécution `python3 carrousel_*.py`
```bash
# Vérifier les dépendances
pip list

# Réinstaller Playwright
pip install --upgrade playwright
playwright install chromium
```

### PDF ne se génère pas
- Connexion internet (Google Fonts) ?
- Chromium installé ? → `playwright install chromium`
- Espace disque ?

---

## 📞 **Support**

- **Repo GitHub** : `https://github.com/WeAreReForm/kit_reform_carrousel`
- **Fichier principal** : `INSTRUCTIONS.md` (dans le repo)
- **Moteur** : `carrousel_engine.py` (lisible, non modifiable)

---

## 📝 **Résumé final**

1. ✅ GitHub est connecté dans Claude Desktop
2. ✅ Cowork peut accéder à `WeAreReForm/kit_reform_carrousel`
3. ✅ CLAUDE.md et AGENTS.md configurent le plugin
4. ✅ Vous créez des carrousels via des demandes simples à Cowork
5. ✅ Cowork génère Python + PDF
6. ✅ Vous publiez manuellement sur LinkedIn

**Prêt ! Lancez Cowork et créez votre premier carrousel.** 🚀

---

> Quick Start — Cowork Plugin Carrousel Engine  
> Configuré le : 2026-06-01
