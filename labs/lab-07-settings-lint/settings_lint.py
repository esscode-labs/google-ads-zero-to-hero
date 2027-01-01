"""Lab 7 starter: lint the settings of a Search campaign (synthetic campaign for Juniper Bakehouse).

settings_lint(campaign) gets a dict such as:
  {"networks": {"search_partners": false, "display": false},
   "location_option": "presence", "locations": ["United States"], "languages": ["en"],
   "account_time_zone": "America/Chicago",
   "schedule": [{"days": ["mon", "tue"], "start": 7, "end": 22}]}
Names of options and their defaults differ by version and interface: check the current Google Ads help (UNVERIFIED).

Return a sorted list of codes (empty when the settings are fine):
  SEARCH_PARTNERS_ON      networks.search_partners is true
  DISPLAY_ON              networks.display is true
  LOCATION_OPTION_BROAD   location_option is anything other than "presence" (people physically in the place)
  NO_LOCATION             "locations" is missing or empty
  NO_LANGUAGE             "languages" is missing or empty
  NO_TIME_ZONE            account_time_zone is missing or empty
  SCHEDULE_BAD_HOURS      a schedule entry whose start is not below its end, or outside 0..24
  SCHEDULE_OVERLAP        two schedule entries (with valid hours) cover the same day and overlapping hours;
                          hours 7-12 and 12-18 touch but do NOT overlap
"""


def settings_lint(campaign):
    codes = set()
    # TODO: fill codes using the rules above
    return sorted(codes)
