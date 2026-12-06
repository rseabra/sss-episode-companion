#!/usr/bin/env python3
import json
import sys

def get_roman_camps():
    return {
        "roman_camps": {
            "children": ["totorum", "aquarium", "laudanum", "compendium"]
        },
        "totorum": {
            "hosts": ["centurion_caius_bonus", "legionary_marcus"]
        },
        "aquarium": {
            "hosts": ["centurion_crismus_bonus"]
        },
        "laudanum": {
            "hosts": ["centurion_hocus_pocus"]
        },
        "compendium": {
            "hosts": ["centurion_tulius_octopus"]
        },
        "_meta": {
            "hostvars": {
                "centurion_caius_bonus": {"faction": "rome", "alert_level": "high", "garrison_size": 120, "inventory_source": "dynamic"},
                "legionary_marcus": {"faction": "rome", "alert_level": "low", "garrison_size": 120, "inventory_source": "dynamic"},
                "centurion_crismus_bonus": {"faction": "rome", "alert_level": "medium", "garrison_size": 95, "inventory_source": "dynamic"},
                "centurion_hocus_pocus": {"faction": "rome", "alert_level": "low", "garrison_size": 80, "inventory_source": "dynamic"},
                "centurion_tulius_octopus": {"faction": "rome", "alert_level": "high", "garrison_size": 110, "inventory_source": "dynamic"}
            }
        }
    }

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--list":
        print(json.dumps(get_roman_camps(), indent=2))
    elif len(sys.argv) == 3 and sys.argv[1] == "--host":
        roman_camps = get_roman_camps()
        print(json.dumps(roman_camps["_meta"]["hostvars"][sys.argv[2]]))
    else:
        sys.exit(1)
