from collections import defaultdict


def group_events_by_bowler(events):
    grouped = defaultdict(list)
    for e in events:
        grouped[e.bowler_id].append(e)
    return grouped


def calculate_metrics(events):
    balls = sum(1 for e in events if e.is_legal_delivery)
    runs = sum(e.runs_off_bat + e.extras for e in events)
    wickets = sum(1 for e in events if e.is_wicket)

    dot_balls = sum(
        1 for e in events
        if e.is_legal_delivery and (e.runs_off_bat + e.extras) == 0
    )

    overs = balls // 6 + (balls % 6) / 10 if balls else 0

    economy = (runs / balls * 6) if balls else 0
    economy = round(economy, 2)

    dot_percentage = (dot_balls / balls * 100) if balls else 0
    dot_percentage = round(dot_percentage, 2)

    return {
        "balls": balls,
        "runs": runs,
        "wickets": wickets,
        "dot_balls": dot_balls,
        "overs": round(overs, 1),
        "economy": economy,
        "dot_percentage": dot_percentage
    }


def compute_bowler_score(metrics):
    """
    Transparent scoring logic:
    - Wickets heavily weighted
    - Lower economy preferred
    - Dot ball pressure adds value
    """
    return (
        metrics["wickets"] * 25
        - metrics["economy"] * 2
        + metrics["dot_percentage"] * 0.5
    )


def get_top_bowler(payload):
    events = payload.events

    if not events:
        return {"message": "No data available"}

    grouped = group_events_by_bowler(events)

    best_bowler = None
    best_score = float("-inf")
    best_metrics = None

    all_bowlers = []

    for bowler_id, bowler_events in grouped.items():
        metrics = calculate_metrics(bowler_events)
        score = compute_bowler_score(metrics)

        bowler_data = {
            "bowler_id": bowler_id,
            **metrics,
            "performance_score": round(score, 2)
        }

        all_bowlers.append(bowler_data)

        if score > best_score:
            best_score = score
            best_bowler = bowler_id
            best_metrics = bowler_data

    return {
        "top_bowler": best_metrics,
        "all_bowlers": sorted(
            all_bowlers,
            key=lambda x: x["performance_score"],
            reverse=True
        )
    }