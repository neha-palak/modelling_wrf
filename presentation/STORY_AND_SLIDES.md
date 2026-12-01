# Monsoon arrives: how a Bay of Bengal low washed Delhi's air (mostly)

**WRF-Chem 02_CTRL_NOISE run, 22–27 June 2023, 10 Indian cities, 3-hourly output**
Target: 15–20 min, about 12 slides at roughly 1.5 min each.

All times below are **IST** (model output is UTC; IST = UTC + 5:30).
New figures are in `presentation/figures/` (regenerate with `python3 presentation/make_story_figures.py`).
Existing kit plots are in `wrf_classroom_kit/WRF_Classroom_Work/RESULTS/WRF_02_CTRL_NOISE_full_complete_Plots/`.

---

## Why this week is a good story

In real life, the southwest monsoon reached **Delhi and Mumbai on the same day, 25 June 2023**. IMD said this had not happened since 1961. The model window covers that onset. So we can tell one story that links the meteorology to the air quality:

> A low-pressure system over the Bay of Bengal → moist easterly winds push up the Gangetic plain → they meet a hot, dusty Delhi → convective storm → rain washes out the dust → but at night the boundary layer collapses and combustion pollution comes back.

## The 8 variables (and the job each one does in the story)

| # | Variable | Role in the story |
|---|---|---|
| 1 | **PSFC** surface pressure | The *driver*: low pressure over the Bay / Kolkata |
| 2 | **U10 / V10, wind speed** | The *delivery*: wind turns from westerly (Thar desert) to easterly (Bay moisture) |
| 3 | **Q2** humidity | The *fuel*: moisture surge into Delhi |
| 4 | **T2** temperature | The *trigger*: 41 °C heat makes the atmosphere unstable |
| 5 | **RAINC + RAINNC** rain | The *event*: who got rain, and what kind |
| 6 | **PBLH** boundary-layer height | The *lid*: controls how much air pollution is mixed into |
| 7 | **PM2.5 / PM10 / TOT_DUST** | The *response*: natural dust vs total particulates |
| 8 | **BC1** black carbon | The *twist*: combustion pollution that rain does not fix |

(SO2, HFX, SWDOWN only show up in the correlation slide, as supporting evidence.)

---

## Slide-by-slide

### 1. Title + the hook (1 min)
"On 25 June 2023 the monsoon reached Delhi and Mumbai on the same day, for the first time in 62 years. What did our model see, and what did it do to the air we breathe?"
Visual: `maps/full/02_CTRL_NOISE/RAIN_RATE.gif` playing in the background.

### 2. Setup: model, domain, cities (1 min)
WRF-Chem, India domain (67–98°E, 6–38°N), 3-hourly output, 10 cities. Run `02_CTRL_NOISE`. List the 8 variables with their roles (table above).
Mention **one caveat** now so nobody asks later: the first output time (22 Jun 05:30 IST) is spin-up. Radiation, PBLH and dust are all exactly 0 there, so we drop it.

### 3. The driver: surface pressure (1.5 min)
Figure: **`02_pressure_anomaly.png`** (pressure minus each city's own mean).
- Kolkata's pressure falls about **10 hPa** (1003 → 992 hPa) between 23 Jun evening and 24 Jun morning. The other cities only show the small daily wobble (±2 hPa).
- That is a monsoon low/depression over the Bay of Bengal and Gangetic West Bengal. Lows like this pull the monsoon trough northwest along the Gangetic plain.
- **Why plot the anomaly?** Raw PSFC mostly measures elevation: Bengaluru ~908 hPa (≈900 m above sea level), Pune/Hyderabad ~942, Jaipur ~951, Delhi ~972. Also show `02b_pressure_980_1020.png`, the 980–1020 hPa view asked for in objective.txt. Point out that the high-altitude cities fall off that scale. That's a nice teaching moment.
- Bonus: the regular twice-a-day ±1–2 hPa wiggle in every city is the **atmospheric tide**, driven by solar heating.

### 4. The delivery: wind turns around (1.5 min)
Figure: `01_delhi_monsoon_arrival.png`, U10 panel; plus kit GIFs `U10.gif` / `WIND_SPEED.gif`.
- Delhi U10 is **westerly (+3 to +5 m/s) on 22–24 Jun**, i.e. air from the Thar desert, hot and dusty.
- From the evening of 24 Jun it flips to **easterly (−2 to −4.3 m/s)**. That is the moist monsoon current coming up the Gangetic plain from the Bay low.
- Kolkata winds strengthen to 7–8 m/s from the east and northeast on 24 Jun, with cyclonic turning around the low.
- Mumbai stays **steady westerly, 4–6 m/s**, all week: the Arabian Sea branch of the monsoon blowing onshore.
- Caveat: U10/V10 are *grid-relative*, not exactly east/north. Say "roughly east-west".
- **Expect the question "doesn't air flow toward the low, not away from it?"** Air does flow from high to low pressure, but over large distances Earth's rotation (Coriolis) turns it. So it circles the low anticlockwise (Northern Hemisphere) instead of rushing straight in. Near the ground, friction lets it spiral slightly inward, and that converging air rises and makes the rain. The monsoon low sits at the eastern end of a long low-pressure trough running from the Bay northwest to Rajasthan. Delhi is on the **north side** of that trough, where anticlockwise flow blows **east → west**. So Bay moisture is carried *around* the low's northern side and up the Gangetic plain. Mumbai is on the **south side**, where the flow is **west → east**, so Mumbai's rain comes from the Arabian Sea, not the Bay.

### 5. The fuel and the trigger: humidity + heat (1.5 min)
Figure: `01_delhi_monsoon_arrival.png`, T2 and Q2 panels.
- 23–24 Jun: Delhi hits **40–41 °C** and Q2 drops to ~14 g/kg. This is the hot, dry, pre-monsoon state.
- Once the easterlies arrive, **Q2 jumps 14 → 22 g/kg in about 12 hours** (night of 24–25 Jun).
- **Inference (conditional instability):** a very hot surface plus a sudden load of low-level moisture means a parcel lifted from the surface becomes buoyant. CAPE builds up and the atmosphere is "loaded". It only needs a trigger: daytime heating, convergence along the monsoon trough, or outflow from nearby storms.
- This is where **ERA5 CAPE** (objective.txt) fits. See the "To do" section below.

### 6. The event: rain, and who got it (2 min)
Figure: **`03_rain_totals.png`** + kit `RAIN_RATE.gif`, `RAINNC.gif`.
- Delhi **177 mm**, Mumbai 112, Kolkata 103, Jaipur 45. Ahmedabad and Pune get only ~3 mm.
- Delhi's rain falls in one burst, **26 Jun ~02:30–14:30 IST, with peaks of 17–20 mm/h**. About 120 mm of it is **RAINNC (grid-scale)**. So the model resolved an organised storm system, not just scattered convection.
- Mumbai's rain is almost all **RAINC (convective scheme)**, steady every day. That's typical of onshore monsoon flow hitting the Western Ghats.
- **Mumbai vs Pune** (about 120 km apart): 112 mm vs 3 mm. This is the classic **Western Ghats rain shadow**. Moist air rises and rains out on the windward side, then sinks and dries on the leeward side. Pune sits at about 943 hPa, i.e. on the plateau.
- **Model vs reality:** the real monsoon onset rain in Delhi came on **25 Jun**. The model puts it **about a day late (26 Jun)** and probably too heavy. That's an honest, normal model-timing error; check against IMD Safdarjung station data if you can.

### 7. The lid: boundary-layer height (1.5 min)
Figure: **`04_delhi_diurnal_pblh_pm25.png`** + kit `PBLH.gif`.
- Delhi PBLH: **~1800–2500 m in the afternoon, ~100–200 m at night.** That's roughly a 10× change in the volume pollution is mixed into.
- The sun heats the ground, sensible heat flux (HFX up to 311 W/m²) drives thermals, and the mixed layer grows. After sunset the surface cools, a stable layer forms, and the lid comes down.
- Across all cities, PBLH correlates with sunlight (r ≈ 0.76) and sensible heat (r ≈ 0.78). The physics checks out.

### 8. The response, part 1: daily pollution cycle (1.5 min)
Same figure, bottom panel.
- Delhi PM2.5 is **lowest at 11:30 (135 µg/m³)** and **highest at 23:30 (271 µg/m³)**. That's the exact mirror of PBLH.
- Emissions don't halve at midday. The same emissions are being diluted into a much deeper layer.
- Kit vertical profiles (`city_vertical/delhi/PM2_5_DRY.png`, `profile_animations/PM2_5_DRY.gif`) show this directly: pollution gets trapped in the bottom few hundred metres at night.
- For reference: India's 24-h PM2.5 standard is 60 µg/m³ and WHO's guideline is 15. Delhi is 2–4× the Indian limit even at its *cleanest* hour (in this model).

### 9. The response, part 2: washout (2 min) — the key slide
Figures: **`05_delhi_before_after_rain.png`** + aerosol panel of `01_delhi_monsoon_arrival.png`.
- After the rain, compared with before: **Dust −87%, PM10 −51%, PM2.5 −34%**, temperature −19%.
- Dust peaked at **614 µg/m³ on 22 Jun**. That's dust raised by hot westerly winds over dry soil, and its correlation with temperature is r = 0.65. After rain it stays near zero, even into the evening.
- **Two mechanisms, and the order matters:**
  1. *Wet scavenging*: raindrops collect coarse particles efficiently. Coarse particles (PM10 and dust) fall the most, fine PM2.5 less.
  2. *Source shutdown*: wet soil can't emit dust. That's why dust stays low after the rain stops, while other pollutants recover.
- **PM2.5 drops less than PM10** because fine particles are harder to scavenge and they keep being emitted (traffic, industry, cooking).

### 10. The twist: black carbon goes UP (1.5 min)
- After the rain, **BC rises by 59%**. PM2.5 also bounces back to **415 µg/m³ on the night of 26–27 Jun**, after briefly dropping to 21 at midday on 26 Jun.
- **Why?**
  - Rain cooled the surface and the clouds cut the sunlight (SWDOWN −73%). So there's little convective mixing, and the mean PBLH falls from **943 m to 310 m**.
  - BC comes from combustion, and those sources don't stop for rain.
  - Fresh BC is **hydrophobic**, so it's scavenged less efficiently than dust or sulfate.
- Evidence: in Delhi, BC correlates −0.80 with sensible heat flux and −0.59 with PBLH. **BC is controlled by mixing, dust is controlled by wind and heat.** The two pollutants respond to completely different physics.
- Takeaway line: *"The monsoon cleans natural dust from the air, but it does not fix man-made pollution."*

### 11. Correlation matrix: the whole story in one picture (1.5 min)
Figure: **`06_corr_delhi.png`** (also `06b_corr_all_cities.png`).
Walk through 4 cells:
- Sunlight ↔ sensible heat 0.92 ↔ PBLH 0.69: the mixing chain.
- Temperature ↔ dust 0.65: hot, windy days lift dust.
- Black carbon ↔ sensible heat −0.80: night trapping.
- Temperature ↔ rain −0.72: rain cools the city (evaporative and cloud cooling).
Caveat to say out loud: n = 40 time steps, so correlation is not causation. The daily cycle drives a lot of these correlations. Spearman (rank) correlation is used because pollution data is skewed.

### 12. Other cities: same physics, different flavours (1.5 min)
Figure: **`07_pm_by_city.png`**.
- **Delhi and Jaipur:** low PM2.5/PM10 ratio (0.57–0.59), i.e. dominated by coarse dust from the Thar.
- **Surat:** PM2.5 = 185 µg/m³, as high as Delhi, but with the highest fine fraction (0.80) and little dust. That points to industrial and combustion sources (Hazira/textile belt). It's also worth asking whether the emission inventory is over-estimating there. Good discussion point.
- **Kolkata:** least dust (10 µg/m³). It's moist and rainy, with strong winds from the Bay low.
- **Bengaluru:** coolest city (24 °C mean), because it's high up (~900 m).
- **Mumbai:** windy, onshore marine air keeps PM moderate despite being a megacity.

### 13. Model honesty + conclusions (1.5 min)
Things the audience will respect you for noticing:
- **Latent heat flux (LH) is almost zero everywhere** (mean 0.6–7 W/m²), even in rainy Mumbai and Kolkata. A real monsoon surface evaporates 100+ W/m². At the same time HFX is very high (up to 460 W/m² in Mumbai). Possible reasons: soil-moisture initialisation, the land-surface model setup, or the output field itself. That would make the surface too hot and dry, and could exaggerate dust and PBLH.
- Rain timing is about a day late in Delhi.
- The first time step is spin-up (zeros).
- Grid-relative winds; a single grid cell per city (~3 km from the city centre).

**Conclusions (3 bullets):**
1. A Bay of Bengal low drove easterly moisture into a 41 °C Delhi, causing a convective outbreak (~177 mm in the model).
2. Rain removed dust almost completely (−87%) and PM10 by half.
3. Combustion pollution (BC, night-time PM2.5) came straight back, because pollution is controlled by **boundary-layer mixing**, not just by emissions or rain.

---

## Timing check
Slides 1–2: 2 min · 3–6: 6.5 min · 7–10: 6.5 min · 11–13: 4.5 min → **~19.5 min**. If you're short on time, drop slide 12 or 11.

## Possible splits for a team
- Person A: slides 1–4 (setup, pressure, wind)
- Person B: slides 5–6 (instability, rain)
- Person C: slides 7–10 (PBL and pollution, the core)
- Person D: slides 11–13 (correlations, cities, critique)

## Still to do from objective.txt
- **CAPE from ERA5 (22–27 Jun 2023), from AWS S3 instead of CDS.** The NSF-NCAR ERA5 mirror is a public, no-login bucket: `s3://nsf-ncar-era5/e5.oper.an.sfc/202306/`. The CAPE file is named like `e5.oper.an.sfc.128_059_cape.ll025sc.2023060100_2023063023.nc`. Open it lazily with `xarray` + `s3fs` (`anon=True`) and subset to India and 22–27 Jun, so you don't download the whole month. Expect high CAPE over Delhi on 24–25 Jun, then a collapse after the storm. That would directly prove slide 5.
- Check the observed Delhi rainfall on 25–26 June 2023 (IMD Safdarjung) for slide 6.
