# Who may do what, at which scope, by which route? A toy access model.
ROLES = {                       # role name -> actions it allows
    "Contributor": {"manage"},                     # control plane only
    "Storage Blob Data Reader": {"read"},          # data plane
    "Storage Blob Data Contributor": {"read", "write"},
    "AcrPull": {"pull"},
}
STORE = "/subscriptions/research/resourceGroups/data/storage/cohorts"
ASSIGNMENTS = [                 # (principal, role, scope)
    ("developer", "Contributor", "/subscriptions/research"),
    ("job-identity", "Storage Blob Data Reader", STORE + "/curated"),
    ("job-identity", "Storage Blob Data Contributor", STORE + "/attempts"),
    ("job-identity", "AcrPull", "/subscriptions/research/registry"),
    ("release-identity", "Storage Blob Data Reader", STORE + "/attempts"),
    ("release-identity", "Storage Blob Data Contributor", STORE + "/release"),
]
ROUTES = {("compute-subnet", "storage"), ("compute-subnet", "registry"),
          ("release-subnet", "storage")}           # private endpoints


def within(resource, scope):
    """A grant at a scope applies to the scope and everything beneath it."""
    return resource == scope or resource.startswith(scope + "/")


def authorized(principal, action, resource, assignments=ASSIGNMENTS):
    return any(who == principal and action in ROLES[role]
               and within(resource, scope)
               for who, role, scope in assignments)


def attempt(principal, origin, action, resource, assignments=ASSIGNMENTS):
    """Report the first control that stops the request, if any."""
    service = "registry" if "/registry" in resource else "storage"
    if (origin, service) not in ROUTES:
        return "unreachable"                       # says nothing about access
    if not authorized(principal, action, resource, assignments):
        return "denied"
    return "allowed"


tests = [   # principal, origin, action, resource, expected
    ("job-identity", "compute-subnet", "read",
     STORE + "/curated/cohort-8/part-0.parquet", "allowed"),
    ("job-identity", "compute-subnet", "read",
     STORE + "/raw/notes/part-0.parquet", "denied"),
    ("job-identity", "compute-subnet", "write",
     STORE + "/curated/cohort-8/part-0.parquet", "denied"),
    ("job-identity", "compute-subnet", "write",
     STORE + "/attempts/run-1/scores.parquet", "allowed"),
    ("job-identity", "compute-subnet", "write",
     STORE + "/release/current.json", "denied"),
    ("developer", "compute-subnet", "read",
     STORE + "/curated/cohort-8/part-0.parquet", "denied"),
    ("job-identity", "workstation", "read",
     STORE + "/raw/notes/part-0.parquet", "unreachable"),
]
for principal, origin, action, resource, expected in tests:
    outcome = attempt(principal, origin, action, resource)
    print(f"{principal:13} {origin:14} {action:5} "
          f"{resource.removeprefix(STORE):33} {outcome}")
    assert outcome == expected

# One broad grant at the account scope silently defeats the narrow design.
broad = ASSIGNMENTS + [("job-identity", "Storage Blob Data Reader", STORE)]
leak = attempt("job-identity", "compute-subnet", "read",
               STORE + "/raw/notes/part-0.parquet", broad)
print("after a broad grant, raw notes are:", leak)
assert leak == "allowed"
