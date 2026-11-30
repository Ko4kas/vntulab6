peaks = {
    "Hoverla": 2061,
    "Brebenescul": 2032,
    "Pip Ivan Chernogirsky (Chorna gora)": 2028,
    "Petros": 2020,
    "Gutin Tomnatik": 2016,
    "Rebra": 2001,
    "Menchul": 1998,
    "Pip Ivan Marmarosh": 1936,
    "Turkul": 1933,
    "Smotrych": 1900,
}

top_peaks = sorted(peaks.items(), key=lambda peak: peak[1], reverse=True)[:3]

for name, height in top_peaks:
    print(f"{name}: {height} m")