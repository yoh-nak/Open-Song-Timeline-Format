"""Plan search roots for the draft Tools discovery example without scanning the machine."""

from argparse import ArgumentParser
import json
from pathlib import PurePosixPath, PureWindowsPath


def plan_roots(platform, *, home="", local_app_data="", program_data="",
               xdg_data_home="", xdg_data_dirs="", additional=()):
    """Take locally resolved platform folders and return roots in priority order."""
    if platform == "windows":
        path_type = PureWindowsPath
        user = path_type(local_app_data)
        system = (path_type(program_data),)
        suffix = ("OSTF", "Tools")
    elif platform == "macos":
        path_type = PurePosixPath
        user = path_type(home, "Library", "Application Support")
        system = (path_type("/Library/Application Support"),)
        suffix = ("OSTF", "Tools")
    elif platform == "linux":
        path_type = PurePosixPath
        user = path_type(xdg_data_home) if xdg_data_home else path_type(home, ".local", "share")
        system = tuple(path_type(entry) for entry in (xdg_data_dirs or "/usr/local/share:/usr/share").split(":"))
        suffix = ("ostf", "tools")
    else:
        raise ValueError(f"Unknown platform: {platform}")

    groups = (
        ("user", (user.joinpath(*suffix),)),
        ("additional", (path_type(path) for path in additional)),
        ("system", (path.joinpath(*suffix) for path in system)),
    )
    seen = set()
    roots = []
    for source, paths in groups:
        for path in paths:
            if not path.is_absolute() or path in seen:
                continue
            seen.add(path)
            roots.append({"source": source, "path": str(path)})
    return roots


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=("windows", "macos", "linux"))
    parser.add_argument("--home", default="", help="Resolved user home directory for macOS or Linux")
    parser.add_argument("--local-app-data", default="", help="Resolved Windows LocalAppData known folder")
    parser.add_argument("--program-data", default="", help="Resolved Windows ProgramData known folder")
    parser.add_argument("--xdg-data-home", default="", help="Linux XDG_DATA_HOME value")
    parser.add_argument("--xdg-data-dirs", default="", help="Linux XDG_DATA_DIRS value")
    parser.add_argument("--additional", default=[], action="append", help="User-registered absolute root, in order")
    options = vars(parser.parse_args())
    print(json.dumps(plan_roots(**options), indent=2))


if __name__ == "__main__":
    main()
