import json
from collections import Counter

from kc.domains.region.data_model import get_db
from kc.domains.region.environment import get_tasks, get_tasks_split
from kc.domains.region.tools import RegionTools
from kc.domains.region.utils import REGION_TASK_SET_PATH


def test_region_base_ids_are_unique_and_complete():
    ids = [task.id for task in get_tasks("base")]
    assert len(ids) == len(set(ids)) == 71
    assert Counter(ids) == Counter(get_tasks_split()["base"])


def test_region_ground_truth_matches_database():
    db = get_db()
    for task in json.loads(REGION_TASK_SET_PATH.read_text(encoding="utf-8")):
        conflict = task["user_scenario"]["instructions"]["conflict_info"]
        entity = db.entities[conflict["subject"]]
        assert entity.true_value.casefold() == conflict["truth"].casefold(), task["id"]


def test_great_wall_location_works_with_region_tools():
    tools = RegionTools(get_db())
    landmark = "The Great Wall of China"
    location = "Northern China"
    assert landmark in tools.calculate_shipping(location)["known_landmarks"]
    assert landmark in tools.book_flight_ticket(location)["attractions"]
    assert tools.get_current_weather(location)["location"] == location
