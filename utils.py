import datetime
import pytz
import requests
import colorama


_timezone = pytz.timezone('US/Eastern')

def get_current_year() -> int:
    return datetime.datetime.now(_timezone).date().year

def get_current_day(year: int) -> int | None:
    date = datetime.datetime.now(_timezone).date()
    if date.year != year or date.month != 12 or date.day > 25:
        return None
    return date.day

def download_input(year: str, day: int) -> str:
    with open('session', 'r') as f:
        cookies = {
            'session': f.read()
        }
    url = f'https://adventofcode.com/{year}/day/{day}/input'
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    with requests.get(url, cookies=cookies, headers=headers, stream=True) as r:
        r.raise_for_status()
        return r.text


class IncorrectResult(Exception):
    def __init__(self, *, year: int, day: int, expected, got, title: str):
        self.year: int = year
        self.day: int = day
        self.expected = expected
        self.got = got
        self.title: str = title

    def format(self) -> str:
        magenta = colorama.Fore.MAGENTA
        green = colorama.Fore.GREEN
        red = colorama.Fore.RED
        reset = colorama.Style.RESET_ALL
        location = f'{self.year}/{self.day}'

        return (f'{magenta}Unexpected answer for {location} {self.title}!{reset}\n'
                f'Got:\t{red}{self.got}{reset}\n'
                f'Exp:\t{green}{self.expected}{reset}')

    def __str__(self):
        return self.format()
