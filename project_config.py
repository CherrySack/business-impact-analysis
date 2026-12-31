"""Workspace fields and calculation selection."""
def field(key, label, kind="text", choices=(), default=""):
    return dict(key=key, label=label, kind=kind, choices=choices, default=default)


OWNER = field("owner", "Responsible owner")
NAME = field("name", "Record name")
DATE = field("due", "Next review / due date", "date")
STATUS = field("status", "Status", "select", ("Planned", "In progress", "Complete"))
NOTES = field("notes", "Notes", "long")
LIKELIHOOD = field("likelihood", "Likelihood (1–5)", "scale", default=3)
IMPACT = field("impact", "Impact (1–5)", "scale", default=3)


def project(title, description, fields, metric):
    return dict(title=title, description=description, fields=[NAME, OWNER, *fields, NOTES], metric=metric)


PROJECTS = {
    54: project("Enterprise Business Impact Analysis Platform", "Estimate operational disruption costs and recovery targets.",
                [field("maximum", "Maximum tolerable outage (hours)", "number", default=24),
                 field("target", "Recovery target (hours)", "number", default=8),
                 field("hourly", "Estimated cost per hour", "number", default=1000), STATUS], "bia"),
}

# Additional workflow fields
PROJECTS[54]["fields"].extend([
    field('dependencies', 'Process dependencies', 'long', (), ''),
    field('workaround', 'Workaround', 'long', (), ''),
])
