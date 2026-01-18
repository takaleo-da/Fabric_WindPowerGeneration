# 🌬️ Wind Turbine Power Generation – Microsoft Fabric

## 🎯 Overview

Projet **end-to-end** réalisé sur **Microsoft Fabric** pour analyser la **production d’électricité** d’un parc de **3 éoliennes**, depuis l’ingestion des données jusqu’à la visualisation décisionnelle dans **Power BI**.

Le projet met en œuvre :
- une **architecture en médaillon** (Bronze / Silver / Gold),
- une **orchestration automatisée**,
- un **modèle analytique en étoile**.

---

## 🏗️ Architecture

### Sources
- Données historiques (**CSV**)
- Données quotidiennes (**HTTP / GitHub**)

### Traitements
- 🟤 **Bronze** : données brutes (Lakehouse)
- ⚪ **Silver** : nettoyage & enrichissement (Notebook Python)
- 🟡 **Gold** : modèle analytique (schéma en étoile)

### Consommation
- Modèle sémantique **Power BI**
- Rapports interactifs
- Alertes métiers

### Orchestration
- **Pipeline Microsoft Fabric** (notebooks + notifications)

---

## 🧱 Data Model (Gold Layer)

### Fact
- `fact_wind_power_production`

### Dimensions
- `dim_date`
- `dim_time`
- `dim_turbine`
- `dim_operational_status`

➡️ Modèle optimisé pour **l’analyse**, la **performance** et la **lisibilité métier**.

---

## 📊 Power BI Reports

### Rapport principal
- Production totale par turbine
- Évolution journalière de la production
- Slicer dynamique de période

### Rapport secondaire
- Analyse horaire
- Identification des pics de production

---

## 🔄 Automation & Monitoring

- Orchestration complète via **Fabric Pipeline**
- Exécution quotidienne planifiée
- Rafraîchissement automatique du modèle sémantique
- Alertes **Outlook / Teams** en cas d’échec

---

## 🛠️ Tech Stack

- Microsoft Fabric
- Lakehouse (Delta)
- Notebooks Python (PySpark)
- Fabric Pipelines
- Power BI
- DAX

---

## 🚀 Key Takeaways

- Architecture data moderne et industrialisée
- Séparation claire des responsabilités (**Bronze / Silver / Gold**)
- Automatisation de bout en bout
- Projet orienté **pilotage métier & décisionnel**

---

## 👤 Author

**Léonard TALA KAFFO**  
Data Analyst / Analytics Engineer  
Projet réalisé sur **Microsoft Fabric**
