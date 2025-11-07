Diferenciální evoluce (DE)
```python
python main.py
```

[GitHub](https://github.com/WinterKRALLe/Diferenci-ln-evoluce)

30 nezávislých běhů, dimenze 10 a 30, 200 iterací, populace 50, seed=42


### 1. Sphere

- Na nízké dimenzi (D=10) dosahuje DE/best/1 nejlepšího výsledku (řádově 10⁻¹¹), ale trpí vysokou variabilitou – v některých bězích se zasekne na hodnotách kolem 0.1.  
- jDE je stabilnější, s průměrem kolem 10⁻⁹ a malou odchylkou – ideální pro spolehlivost.  
- DE/rand/1 je nejstabilnější, ale konverguje pomaleji – průměr 2×10⁻⁹.

- Při vyšší dimenzi (D=30) se obrací pořadí:  
  - jDE je nejlepší (průměr 6.6×10⁻²),  
  - DE/rand/1 druhý (1.2×10⁻¹),  
  - DE/best/1 selhává (průměr 4.3) – agresivní exploatace nejlepšího jedince vede k předčasné konvergenci.

Na vysokých dimenzích unimodálních funkcí je jDE nejrobustnější, DE/best/1 rizikový.

---

### 2. Rastrigin

- Na D=10 i D=30 jednoznačně dominuje DE/best/1:  
  - D=10: průměr 12.4, jDE 8.1, rand/1 28.0  
  - D=30: průměr 79.4, jDE 134.8, rand/1 226.2

- DE/best/1 díky silné exploataci nejlepšího jedince lépe uniká z lokálních minim.  
- jDE je druhý – adaptivní parametry pomáhají, ale ne tak rychle jako best/1.  
- DE/rand/1 je nejhorší – přílišná explorace brání hlubší optimalizaci.

Na multimodálních funkcích (s mnoha minimy) je DE/best/1 nejefektivnější – agresivita se vyplácí.

---

### 3. Rosenbrock

- Na D=10 vyhrává DE/best/1 (nejlepší hodnota 0.6), ale s extrémní variabilitou – někdy až 70.  
- jDE a rand/1 jsou stabilnější, s průměrem kolem 5–6.

- Na D=30 se projevuje kletba dimenzionality:  
  - jDE je nejlepší (průměr 152),  
  - rand/1 druhý (130),  
  - DE/best/1 katastrofálně selhává (průměr 1376, nejhorší 8446).

Na složitých údolích ve vyšších dimenzích je jDE nejrobustnější, DE/best/1 nestabilní.

---

## Celkové doporučení podle typu úlohy

| Typ funkce             | Nejlepší algoritmus       | Proč? |
|------------------------|---------------------------|------|
| Jednoduchá, nízká dimenze | DE/best/1             | Rychlá exploatace |
| Multimodální (jakákoli dimenze) | DE/best/1       | Únik z pastí |
| Vysoká dimenze, unimodální | jDE                 | Stabilita, adaptace |
| Složitá topologie (Rosenbrock, D≥30) | jDE         | Robustnost |
| Když potřebuji spolehlivost | jDE nebo rand/1     | Nízká odchylka |

---

## Závěrečné postřehy

1. DE/best/1 je nejrychlejší na jednoduchých a multimodálních úlohách, ale rizikový při vysoké dimenzi.
2. jDE je univerzální šampion – nikdy není nejhorší, na vysokých dimenzích často nejlepší.
3. DE/rand/1 je nejkonzervativnější – pomalý, ale stabilní; vhodný pro exploraci.
4. Adaptivní strategie (jDE) výrazně zvyšují robustnost při rostoucí složitosti.

---
<p align="center">
  <img alt="" src="./de_convergence_comparison1.png">
  <img alt="" src="./de_convergence_comparison2.png">
</p>
Graf konvergence jasně ukazuje:
- Best/1 rychle klesá, ale někdy se zasekne,
- jDE plynule klesá i ve vysokých dimenzích,
- Rand/1 konverguje pomalu, ale jistě.

---