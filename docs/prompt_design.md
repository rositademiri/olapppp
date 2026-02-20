# Prompt Design Document - Tier 2 Builder

## 1. Strategjia e Context Engineering
[cite_start]Sistemi përdor një "System Prompt" që i jep AI-së të gjithë informacionin e nevojshëm për Star Schema-n e datasetit "Global Retail Sales"[cite: 28, 269]. Janë përcaktuar qartë:
- [cite_start]**Dimensions**: Koha, Gjeografia, Produkti, Segmenti i klientit[cite: 273, 274, 275, 276, 277].
- [cite_start]**Measures**: Revenue, Profit, Cost, Quantity[cite: 278, 279, 281, 282].

## 2. Implementimi i Operacioneve OLAP
[cite_start]AI është udhëzuar të kthejë vetëm kod Pandas për këto operacione[cite: 168]:
- [cite_start]**Slice**: Filtër unik (psh. viti 2024)[cite: 25, 169].
- [cite_start]**Dice**: Filtër i shumëfishtë (psh. Electronics në Europe)[cite: 25, 171].
- [cite_start]**Drill-Down**: Kalimi nga Year te Quarter dhe Month[cite: 25, 204, 205].
- [cite_start]**Compare**: Krahasimi i viteve 2023 vs 2024[cite: 171, 232].

## 3. Kontrolli i Gabimeve (Error Handling)
[cite_start]Kodi është strukturuar që të ekzekutojë vetëm variablin 'result', duke shmangur tekstet shpjeguese të AI-së që do të shkaktonin gabime në Python[cite: 166].