"""Print when high water comes on the days after a known one."""

import click
import requests
from dateutil import parser
from dateutil.relativedelta import relativedelta
from jinja2 import Template

LATER_EACH_DAY = relativedelta(minutes=50)
PAGE = Template("{% for t in times %}{{ t.strftime('%a %H:%M') }}\n{% endfor %}")


def high_waters(first: str, days: int) -> list:
    start = parser.parse(first)
    return [
        start + relativedelta(days=n) + LATER_EACH_DAY * n for n in range(days)
    ]


def render(times: list) -> str:
    return PAGE.render(times=times)


def fetch_first(url: str) -> str:
    answer = requests.get(url, timeout=10)
    answer.raise_for_status()
    return answer.json()["high_water"]


@click.command()
@click.argument("first")
@click.option("--days", default=3, show_default=True)
def main(first: str, days: int) -> None:
    """FIRST is a known high water, such as "2025-03-02 09:00"."""
    click.echo(render(high_waters(first, days)), nl=False)


if __name__ == "__main__":
    main()
