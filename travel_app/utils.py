import math

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))

    return R * c

def generate_route_algorithm(pois, city, duration, pace, interest_ids):
    filtered = []

    for poi in pois:
        for pi in poi.poi_interests:
            if pi.interest_id in interest_ids and pi.relevance_score >= 3:
                filtered.append(poi)
                break

    if not filtered:
        filtered = pois

    pace_map = {'slow': 2, 'medium': 4, 'fast': 6, 'extreme': 8}
    per_day = pace_map.get(pace, 4)

    max_pois = duration * per_day
    used_pois = filtered[:max_pois]

    days = []

    for d in range(duration):
        start = d * per_day
        end = start + per_day
        day_pois = used_pois[start:end]

        if not day_pois:
            break

        if len(day_pois) > 1:
            sorted_pois = [day_pois[0]]
            remaining = day_pois[1:]

            while remaining:
                last = sorted_pois[-1]
                nearest = min(remaining, key=lambda p: haversine(
                    float(last.latitude), float(last.longitude),
                    float(p.latitude), float(p.longitude)
                ))
                sorted_pois.append(nearest)
                remaining.remove(nearest)

            day_pois = sorted_pois

        activities = []

        for idx, poi in enumerate(day_pois):
            activities.append({
                'poi_id': poi.poi_id,
                'name': poi.name,
                'lat': float(poi.latitude) if poi.latitude else 0,
                'lon': float(poi.longitude) if poi.longitude else 0,
                'description': poi.description,
                'visit_duration': poi.visit_duration_minutes or 60,
                'price': float(poi.entry_fee_rub) if poi.entry_fee_rub else 0,
                'order': idx + 1
            })

        days.append({'day': d + 1, 'activities': activities})

    return {
        'city_id': city.city_id,
        'city_name': city.city_name,
        'total_days': len(days),
        'days': days
    }