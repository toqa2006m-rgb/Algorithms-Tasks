def select_activities(activities):
    """
    activities: list of tuples (name, start, finish)
    Returns the maximum set of non-overlapping activities using
    Earliest Finish Time (Greedy).
    """
    sorted_activities = sorted(activities, key=lambda item: item[2])

    if not sorted_activities:
        return []

    selected = [sorted_activities[0]]
    last_finish = sorted_activities[0][2]

    for name, start, finish in sorted_activities[1:]:
        if start >= last_finish:
            selected.append((name, start, finish))
            last_finish = finish

    return selected


if __name__ == "__main__":
    lecture_requests = [
        ("a1 Algorithms", 8, 10),
        ("a2 Databases", 9, 11),
        ("a3 Operating Sys.", 10, 12),
        ("a4 AI", 11, 13),
        ("a5 Security", 12, 14),
        ("a6 Networks", 9, 14),
        ("a7 ML", 13, 16),
        ("a8 Compilers", 14, 16),
    ]

    chosen = select_activities(lecture_requests)

    print(f"Maximum lectures in one hall: {len(chosen)}")
    for lecture_name, start_t, finish_t in chosen:
        print(f"- {lecture_name}: {start_t}:00 -> {finish_t}:00")