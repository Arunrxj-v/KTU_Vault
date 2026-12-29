"""Optional read-only Search Console reports for an owner-authorised property."""

import argparse
from datetime import date
import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--property", required=True, help="Verified URL-prefix or sc-domain property")
    commands = parser.add_subparsers(dest="command", required=True)
    analytics = commands.add_parser("performance")
    analytics.add_argument("start", type=date.fromisoformat)
    analytics.add_argument("end", type=date.fromisoformat)
    analytics.add_argument("--dimension", choices=("page", "query"), default="page")
    inspection = commands.add_parser("inspect")
    inspection.add_argument("url")
    args = parser.parse_args()

    token = os.environ.get("SEARCH_CONSOLE_ACCESS_TOKEN")
    if not token:
        parser.error("set a short-lived SEARCH_CONSOLE_ACCESS_TOKEN with webmasters.readonly access")
    if args.command == "performance":
        if args.end < args.start:
            parser.error("end date precedes start date")
        site = quote(args.property, safe="")
        url = f"https://www.googleapis.com/webmasters/v3/sites/{site}/searchAnalytics/query"
        payload = {"startDate": args.start.isoformat(), "endDate": args.end.isoformat(),
                   "dimensions": [args.dimension], "type": "web", "rowLimit": 1000}
    else:
        url = "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect"
        payload = {"siteUrl": args.property, "inspectionUrl": args.url, "languageCode": "en-IN"}
    request = Request(url, data=json.dumps(payload).encode(), method="POST",
                      headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        with build_opener(NoRedirect()).open(request, timeout=15) as response:
            print(json.dumps(json.load(response), indent=2))
    except HTTPError as error:
        parser.exit(1, f"Search Console returned HTTP {error.code}. Check property access and request arguments.\n")
    except URLError:
        parser.exit(1, "Search Console could not be reached.\n")


if __name__ == "__main__":
    main()
