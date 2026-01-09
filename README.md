# InsurTech MCP Server

Insurance policy analysis & risk assessment

## 🎯 3 Éditions pour Chaque Usage

### 🆓 LITE (Gratuit - Open Source)

**Pour qui :** Test, évaluation, courtiers indépendants

**Caractéristiques :**
- Analyse police basique (3 polices)
- Évaluation risque basique
- Comparaison polices basique
- Performance : Baseline (1x)
- Support : Communauté (GitHub issues)
- Usage : Illimité (personnel)
- Documentation : Public docs

**Install:**
```bash
pip install insurtech-mcp
python -m insurtech_mcp
```

---

### 👤 SOLO (One-Time - €2,500)

**Pour qui :** Courtier indépendant, petite agence 1-3 personnes

**Caractéristiques :**
- ✅ **Licence perpétuelle** (pas d'expiration)
- ✅ Performance : 10x vs Lite
- ✅ Analyse police : 10 polices
- ✅ Évaluation risque : Avancée
- ✅ Comparaison polices : Détaillée
- ✅ Rapport sinistre : Basique
- ✅ Support : 30 jours (email)
- ✅ Utilisateurs : 1 seul
- ✅ Updates : 1 an inclus

**Prix :** €2,500 ONE-TIME

**Install:**
```bash
pip install insurtech-mcp
export IABB_LICENSE_KEY="IABB-XXXXX-XXXXX-XXXXX"
python -m insurtech_mcp
```

---

### 🏆 PRO (Annuel - €4,000/an)

**Pour qui :** Cabinet d'assurance 3-10 personnes, compagnie d'assurance

**Caractéristiques :**
- ✅ **Licence annuelle** (renouvellement auto)
- ✅ Performance : 30x vs Lite
- ✅ Fonctions : TOUTES + Signal Loop
- ✅ Analyse police : Illimitée
- ✅ Évaluation risque : Compréhensive
- ✅ Comparaison polices : Illimitée
- ✅ Rapport sinistre : Avancé
- ✅ Multi-assureur : Support tous les assureurs belges
- ✅ Signal Loop : Optimisation automatique
- ✅ Support : Prioritaire illimité
- ✅ Updates : Automatiques inclus
- ✅ SLA : 99% uptime
- ✅ Utilisateurs : Jusqu'à 5

**Prix :** €4,000/an

**Install:**
```bash
pip install insurtech-mcp insurtech-core-pro
export IABB_LICENSE_KEY="IABB-YYYYY-YYYYY-YYYYY"
python -m insurtech_mcp
```

---

## 📊 Comparaison Détaillée

| Fonctionnalité | Lite (Gratuit) | Solo (€2,500) | Pro (€4,000/an) |
|----------------|-----------------|---------------|------------------|
| **Performance** | 1x baseline | 10x | 30x |
| **Analyse police** | 3 polices | 10 polices | Illimitée |
| **Évaluation risque** | Basique | Avancée | Compréhensive |
| **Comparaison polices** | Basique | Détaillée | Illimitée |
| **Rapport sinistre** | ❌ | Basique | Avancé |
| **Multi-assureur** | ❌ | ❌ | ✅ |
| **Signal Loop** | ❌ | ❌ | ✅ |
| **Support** | Communauté | 30 jours email | Prioritaire illimité |
| **Updates** | Public | 1 an inclus | Auto inclus |
| **SLA** | ❌ | ❌ | 99% uptime |
| **Utilisateurs** | 1 | 1 | Jusqu'à 5 |

---

## 🚀 Quick Start (Lite)

1. **Install:**
```bash
pip install insurtech-mcp
```

2. **Configure Claude Desktop:**
```json
{
  "mcpServers": {
    "insurtech_mcp": {
      "command": "python",
      "args": ["-m", "insurtech_mcp"]
    }
  }
}
```

3. **Restart Claude Desktop**

4. **Use in Claude:**
```
Please use InsurTech to analyze this insurance policy and assess the risk...
```

---

## 💰 Pour Choisir Votre Édition

**Choisissez LITE si :**
- ✅ Vous voulez tester gratuitement
- ✅ Courtier indépendant
- ✅ Quelques polices par mois
- ✅ Pas besoin de comparaison avancée

**Choisissez SOLO si :**
- ✅ Courtier indépendant ou petite agence 1-3 personnes
- ✅ 5-10 polices par mois
- ✅ Vous préférez un paiement unique
- ✅ Licence perpétuelle importante
- ✅ Comparaison détaillée nécessaire

**Choisissez PRO si :**
- ✅ Cabinet 3-10 courtiers
- ✅ Compagnie d'assurance
- ✅ 20+ polices par mois
- ✅ Multi-assureur support requis
- ✅ Support prioritaire important
- ✅ Signal Loop pour optimisation

---

## 💡 ROI Calculé

### Scénario Solo : Courtier Indépendant
- **Temps gagné :** 12h/semaine
- **Taux horaire :** €80/h
- **Économie :** 12h × €80 × 52 sem = €49,920/an
- **Investissement :** €2,500 one-time
- **ROI :** 20x la première année

### Scénario Pro : Cabinet 5 Courtiers
- **Temps gagné :** 35h/semaine (5 personnes × 7h)
- **Coût horaire moyen :** €100/h
- **Économie :** 35h × €100 × 52 sem = €182,000/an
- **Investissement :** €4,000/an
- **ROI :** 45.5x

---

## 🏢 Obtenir une Licence Solo ou Pro

### Option 1 : Direct

**Contact :** mcp@iabusinessbooster.be
**Site web :** https://www.iabusinessbooster.be

### Option 2 : Formulaire

1. Visitez : https://www.iabusinessbooster.be/contact
2. Remplissez le formulaire (1 minute)
3. Recevez votre devis sous 24h
4. Signez électroniquement
5. Recevez votre licence immédiatement

### Option 3 : Bundles Multi-MCP

**Bundle Starter (3 MCP) :**
- Solo : €4,700 (vs €5,500 séparés)
- Pro : €7,500/an ou €667/mois

**Bundle Business (6 MCP) :**
- Solo : €8,500 (vs €10,300 séparés)
- Pro : €14,500/an ou €1,292/mois

**Voir :** https://www.iabusinessbooster.be/mcp-portfolio.html

---

## 📚 Documentation

- **[Full API Docs](https://www.iabusinessbooster.be/docs/insurtech-mcp)**
- **[Pricing Details](https://www.iabusinessbooster.be/mcp-portfolio.html)**
- **[Installation Guide](https://www.iabusinessbooster.be/docs/insurtech-mcp/install)**
- **[Examples](https://github.com/David-IABB/insurtech-mcp/tree/main/examples)**

---

## 🔒 Sécurité & Confidentialité

- ✅ Chiffrement AES-256 des données
- ✅ Logs anonymisés (RGPD compliant)
- ✅ Conformité FSMA (Autorité belge)
- ✅ Pas d'export hors UE
- ✅ Aucune donnée client stockée sur cloud public
- ✅ Conformité code de conduite assurance

---

## 🤝 Contributing

Contributions welcome! This is the open-source Lite version.

For Pro features, contact us directly.

---

## 📄 License

- **Lite:** MIT License (free, open-source)
- **Solo:** Commercial license (perpetual)
- **Pro:** Commercial license (annual)

---

## 🏢 About IA Business Booster

[AI-powered automation for European SMEs](https://www.iabusinessbooster.be)

---

**Note:** This repository contains the Lite version only.
Solo and Pro versions include additional features and support.

See [Pricing](https://www.iabusinessbooster.be/mcp-portfolio.html) for details.
