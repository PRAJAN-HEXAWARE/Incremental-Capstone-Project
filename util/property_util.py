
from pathlib import Path


class PropertyUtil:

    @staticmethod
    def get_property_string():
        project_root = Path(__file__).resolve().parent.parent
        config_path = project_root / "resources" / "db.properties"

        if not config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {config_path}"
            )

        properties = {}

        with open(config_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                key, separator, value = line.partition("=")

                if not separator:
                    raise ValueError(
                        f"Invalid configuration entry: {line}"
                    )

                properties[key.strip().lower()] = value.strip()

        required = [
            "driver",
            "server",
            "database",
            "trusted_connection"
        ]

        for key in required:
            if not properties.get(key):
                raise ValueError(
                    f"Missing database property: {key}"
                )

        connection_string = (
            f"DRIVER={{{properties['driver']}}};"
            f"SERVER={properties['server']};"
            f"DATABASE={properties['database']};"
            f"Trusted_Connection={properties['trusted_connection']};"
        )

        return connection_string
