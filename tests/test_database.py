from datetime import date
from unittest.mock import MagicMock

import database


def test_store_ranking_formats_points_to_three_decimals(monkeypatch):
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    cursor.fetchall.return_value = []
    monkeypatch.setattr(database, "connection", connection)

    database.store_ranking_in_db(
        {
            "all": [
                {
                    "athlete_id": "1515",
                    "full_name": "Justine Hobson",
                    "list": "women",
                    "race_points_rank": 1,
                    "sum_top_5_race_points": 5873.5689999999995,
                }
            ]
        },
        date(2026, 11, 30),
    )

    inserted_rows = cursor.executemany.call_args.args[1]
    assert inserted_rows[0][-1] == "5873.569"


def test_reload_age_records_compares_ranking_points_numerically(monkeypatch):
    connection = MagicMock()
    cursor = MagicMock()
    connection.cursor.return_value.__enter__.return_value = cursor
    monkeypatch.setattr(database, "connection", connection)

    database.reload_age_records()

    insert_query = cursor.execute.call_args_list[1].args[0]
    assert "ORDER BY rh.ranking_points::numeric DESC" in insert_query
    assert "rh.ranking_points::numeric > (3500::numeric * ag.age_adjustment::numeric)" in insert_query
    assert "ranking_points::double precision AS ranking_points" in insert_query
