#!/usr/bin/env python3
"""Génère un jeu de données de démonstration réaliste pour les screenshots de Pacing Quest.

Histoire racontée : 180 jours, sept « dépassements » suivis chacun de deux jours de crash,
fatigue moyenne qui descend doucement, sommeil réparateur de plus en plus fréquent.
Le dernier jour (aujourd'hui) est volontairement laissé vide.
"""
import csv
import math
import random
import sys
from datetime import date, timedelta

rng = random.Random(2026)
DAYS = 180
last_day = date(2026, 11, 29)
first_day = last_day - timedelta(days=DAYS - 1)

EVENTS = [14, 36, 58, 83, 110, 141, 168]  # jour du dépassement ; crash les 2 jours suivants

GOOD = [
    "Bonne nuit, réveil sans trop de brouillard. Une petite marche de 15 minutes, pause avant que la fatigue ne s'installe.",
    "Journée stable. Deux tâches légères le matin, sieste l'après-midi. Je garde le même rythme demain.",
    "Courses en ligne plutôt qu'en magasin : ça m'a évité de dépasser mes limites.",
    "Déjeuner avec une amie, une heure maximum. Rentrer au calme ensuite a fait toute la différence.",
    "Belle lumière ce matin, café sur le balcon. L'énergie était là, je l'ai répartie sur toute la journée.",
    "Quelques mails le matin, puis repos complet. Le chrono a bien fonctionné.",
    "Moins de douleurs qu'hier. Étirements doux, puis un podcast sur le canapé.",
    "J'ai cuisiné en deux étapes, avec une pause au milieu. Dîner prêt sans en payer le prix demain.",
    "Rendez-vous en visio de 30 minutes. Pause dans le noir juste après, ça aide.",
    "Journée correcte. Rien d'exceptionnel, et c'est très bien comme ça.",
    "Sommeil réparateur pour la troisième nuit de suite. À noter pour voir si ça se confirme.",
    "Un peu de jardinage, 20 minutes chrono. Arrêt volontaire alors que j'avais encore envie.",
    "Appel avec ma sœur, assez court pour rester agréable. Repos ensuite.",
    "Matinée lente, après-midi plus claire. J'ai pu lire quelques pages sans relire trois fois.",
]
MID = [
    "Réveil lourd, brouillard cérébral jusqu'à midi. J'ai annulé une activité pour garder de l'énergie.",
    "Journée en demi-teinte. Beaucoup de repos, peu de concentration.",
    "Mal dormi, donc journée au ralenti. Priorité à l'essentiel.",
    "Mal de tête en fin de journée. Écrans réduits, lumière tamisée.",
    "Fatigue qui monte l'après-midi. J'ai écourté la réunion et fait une vraie pause à 15 h.",
    "Un peu de tout aujourd'hui : un coup de fil, une lessive, et déjà plus de réserve.",
    "Journée froide et grise, corps raide. Chaleur, tisane, repos.",
    "Trop de stimulation hier ? Aujourd'hui je le sens. Journée très calme.",
    "Pas de crash, mais pas loin. Je m'allège sur le reste de la semaine.",
]
LEAD = [
    "Journée d'anniversaire, plus longue que prévu. C'était beau, mais j'ai dépassé ma limite.",
    "Déménagement d'un ami : j'ai voulu aider un peu trop longtemps.",
    "Grosse journée de rendez-vous. J'aurais dû en annuler un.",
    "Restaurant puis cinéma, deux sorties de trop. À noter pour la prochaine fois.",
    "Journée de travail intense, pas de pause. J'ai senti le seuil passer sans m'arrêter.",
    "Visite familiale : agréable mais longue, beaucoup d'émotions.",
    "Trajet en train et marche, plus que d'habitude.",
]
CRASH_1 = [
    "Crash. Épuisement total, impossible de me concentrer. Volets fermés, silence, rien d'autre aujourd'hui.",
    "Malaise post-effort comme prévu. Je reste au lit et j'attends que ça passe.",
    "Le crash est là, douleurs musculaires et nuit agitée. Je ne force rien.",
]
CRASH_2 = [
    "Deuxième jour de crash. Repas simples, hydratation, aucun écran.",
    "Toujours dans le crash. Je note pour mieux m'organiser la prochaine fois.",
    "Le crash dure. Je laisse passer, sans culpabiliser.",
]
RECOVERY = [
    "Premiers signes d'amélioration, mais je reste en mode prudence.",
    "Retour doucement vers la normale. Journée de reprise très calme.",
]

pools = {k: rng.sample(v, len(v)) for k, v in dict(good=GOOD, mid=MID, lead=LEAD, c1=CRASH_1, c2=CRASH_2, rec=RECOVERY).items()}
cursor = {k: 0 for k in pools}


def pick(kind):
    items = pools[kind]
    cursor[kind] = (cursor[kind] + 1) % len(items)
    return items[cursor[kind] - 1]


def clamp(x, lo=0, hi=10):
    return max(lo, min(hi, int(round(x))))


crash_days = {e + 1 for e in EVENTS} | {e + 2 for e in EVENTS}
lead_days = set(EVENTS)
recovery_days = {e + 3 for e in EVENTS}

rows = []
for d in range(DAYS):
    day = first_day + timedelta(days=d)
    progress = d / (DAYS - 1)
    weekday = day.weekday()  # 0 = lundi
    week = math.sin(2 * math.pi * d / 7.0)

    is_lead = d in lead_days
    is_crash = d in crash_days
    is_recovery = d in recovery_days

    # Charges d'activité : jours de repos le dimanche, quelques pics en semaine
    physical = clamp(3.4 - 1.0 * progress + 0.8 * week + rng.gauss(0, 0.9) - (2 if weekday == 6 else 0))
    mental = clamp(4.6 + 0.9 * week + rng.gauss(0, 1.0) - (2.5 if weekday == 6 else 0))
    emotional = clamp(2.6 + rng.gauss(0, 1.1))

    if is_lead:
        physical = clamp(7.5 + rng.gauss(0, 0.6))
        mental = clamp(7 + rng.gauss(0, 0.8))
        emotional = clamp(6.5 + rng.gauss(0, 0.8))
    if is_crash:
        physical, mental, emotional = clamp(0.8 + rng.random() * 1.2), clamp(1 + rng.random() * 1.5), clamp(1 + rng.random() * 1.5)
    if is_recovery:
        physical, mental, emotional = clamp(1.5 + rng.random()), clamp(2.5 + rng.random()), clamp(2 + rng.random())

    load = (physical + mental + emotional) / 3
    base = 6.4 - 1.5 * progress  # tendance : la fatigue moyenne baisse doucement
    fatigue = clamp(base + 0.28 * (load - 4) + 0.5 * week + rng.gauss(0, 0.8))
    if is_lead:
        fatigue = clamp(7 + rng.random() * 1.2)
    if is_crash:
        fatigue = 9 if d - 1 in lead_days else 8
    if is_recovery:
        fatigue = clamp(6.4 + rng.random() * 0.8)
    fatigue = max(fatigue, 2)

    sleep_good = rng.random() < (0.45 + 0.25 * progress)
    if is_crash or (d - 1) in lead_days or is_lead:
        sleep_good = False
    if is_recovery:
        sleep_good = rng.random() < 0.5

    pain = clamp(0.42 * fatigue + rng.gauss(0, 0.8) - 0.4 + (2 if is_crash else 0))
    gut = clamp(rng.choice([0, 0, 1, 1, 2]) + (1 if is_crash else 0))
    neuro = clamp(0.35 * fatigue + 0.2 * mental + rng.gauss(0, 0.8) - 0.6 + (1.5 if is_crash else 0))

    if is_crash:
        mood = 0
    elif is_lead:
        mood = 2 if rng.random() < 0.6 else 1  # on se sent bien... avant de payer
    elif fatigue <= 4:
        mood = 2
    elif fatigue <= 6:
        mood = 1
    else:
        mood = 0

    # Notes : toujours les jours marquants, environ une journée sur deux sinon
    note = ""
    if is_lead:
        note = pick("lead")
    elif d - 1 in lead_days:
        note = pick("c1")
    elif d - 2 in lead_days:
        note = pick("c2")
    elif is_recovery:
        note = pick("rec")
    elif rng.random() < 0.52:
        note = pick("good") if mood == 2 else pick("mid") if mood == 1 else pick("mid")

    rows.append([
        day.strftime("%d/%m/%Y"), mood, physical, mental, emotional,
        1 if sleep_good else 0, fatigue, pain, gut, neuro, 1 if is_crash else 0, note,
    ])

header = ["date", "humeur", "act physique", "act mental", "act emotion", "sommeil reparateur",
          "fatigue", "douleurs", "digestif", "neurologique", "crash", "notes"]

out = sys.argv[1]
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    w.writerow(header)
    w.writerows(rows)

fat = [r[6] for r in rows]
print(f"{len(rows)} jours, du {rows[0][0]} au {rows[-1][0]}")
print(f"fatigue moyenne : 30 premiers jours {sum(fat[:30])/30:.1f}, 30 derniers {sum(fat[-30:])/30:.1f}")
print(f"crashs : {sum(r[10] for r in rows)} jours, notes : {sum(1 for r in rows if r[11])} jours")
