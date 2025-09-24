weather_information = [
    {'prefecture': '東京都', 'station': '池袋', 'temperature': 6.5},
    ...
]

def main():
    weather_information = [
        {'prefecture': '東京都', 'station': '池袋', 'temperature': 6.5},
        {'prefecture': '東京都', 'station': '新宿', 'temperature': 7.5},
        {'prefecture': '東京都', 'station': '渋谷', 'temperature': 6.0},
        {'prefecture': '神奈川県', 'station': '横浜', 'temperature': 8.0},
        {'prefecture': '神奈川県', 'station': '川崎', 'temperature': 7.0},
        {'prefecture': '神奈川県', 'station': '厚木', 'temperature': 9.0},
        {'prefecture': '大阪府', 'station': '梅田', 'temperature': 13.0},
        {'prefecture': '大阪府', 'station': '京橋', 'temperature': 12.5},
        {'prefecture': '大阪府', 'station': '堺', 'temperature': 14.0},
    ]

    # Q1. 全国の平均気温
    total_temp = sum(d['temperature'] for d in weather_information)
    avg_temp = total_temp / len(weather_information)
    print(f"Q1. 全国の平均気温: {avg_temp:.1f}℃")

    # Q2. 都道府県ごとの平均気温
    from collections import defaultdict

    temp_by_pref = defaultdict(list)
    for data in weather_information:
        temp_by_pref[data['prefecture']].append(data['temperature'])

    print("Q2. 都道府県ごとの平均気温:")
    avg_by_pref = {}
    for pref, temps in temp_by_pref.items():
        avg = sum(temps) / len(temps)
        avg_by_pref[pref] = avg
        print(f"  {pref}: {avg:.1f}℃")

    # Q3. 最も平均気温が高い都道府県
    hottest_pref = max(avg_by_pref, key=avg_by_pref.get)
    print(f"Q3. 最も平均気温が高い都道府県: {hottest_pref}")

if __name__ == '__main__':
    main()
