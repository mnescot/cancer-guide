"""Optional offline checks against the reviewed OpenAI plugin source files.

Pass the Life Science Research plugin's skills directory as the only argument.
The notebook does not require this optional checkout. Run without Python -O.
"""
import json
import os
import sys
from hashlib import sha256
from pathlib import Path
from unittest.mock import Mock, patch

DIGESTS = {
    "ncbi_entrez": (
        "ddd4783741f755accc55ed61a100204a867a9b22eceffdb80259be6473df5404"
    ),
    "clinicaltrials_client": (
        "0bfa62204b95e67cda17a84ab3b2fbaabfdaa25ea4de08a20ec548b2896ae891"
    ),
    "ncbi_pmc": (
        "5175d3125ec96afa91e84e209781eaf0d00a570d6c36ba30a4e8c022fc6b989a"
    ),
}


def replay(directory, skill, name, body, request):
    path = directory / (skill + "-skill") / "scripts" / (name + ".py")
    code = path.read_bytes()
    if sha256(code).hexdigest() != DIGESTS[name]:
        raise ValueError(f"Unreviewed source revision for {name}")
    # Keep the original request parser and response code. Supply the transport.
    response = Mock()
    response.headers = {}
    response.text = body if isinstance(body, str) else json.dumps(body)
    response.json.return_value = body
    transport = Mock()
    transport.get.return_value = response
    transport.Session.return_value.get.return_value = response
    scope = {"__name__": "offline_test"}
    with patch.dict(sys.modules, requests=transport), patch.dict(
        os.environ, {}, clear=True
    ):
        exec(compile(code, str(path), "exec"), scope)
        return scope["execute"](request)


def main(skills):
    page = {"esearchresult": {"count": "6", "retstart": "0",
                              "retmax": "3", "idlist": ["1", "2", "3"]}}
    query = {"endpoint": "esearch", "params": {"db": "pubmed",
             "term": "fictional", "retmode": "json", "retmax": 3}}
    args = (skills, "ncbi-entrez", "ncbi_entrez", page)
    default = replay(*args, query)
    full = replay(*args, dict(query, record_path="esearchresult"))
    assert default["record_count_available"] == 3 and not default["truncated"]
    assert full["summary"]["count"] == "6"
    print("Entrez preview 3, source total 6")

    body = {"totalCount": 6, "studies": [{"id": i} for i in range(3)],
            "nextPageToken": "more"}
    trial = replay(skills, "clinicaltrials", "clinicaltrials_client",
                   body, {"action": "studies", "max_pages": 1})
    assert trial["truncated"] and trial["next_page_token"] == "more"
    assert trial["record_count_available"] == 6
    print("Registry preview 3, source total 6, next token present")

    xml = '<OA><error code="idIsNotOpenAccess">No file</error></OA>'
    oa = replay(skills, "ncbi-pmc", "ncbi_pmc", xml,
                {"params": {"id": "fictional"}})
    assert oa["ok"] and "error" in oa["summary"]["OA"]
    print("PMC XML parsed, no file supplied")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
