"""Compare the deployed model layer with a locally audited release."""
from http.client import HTTPConnection, HTTPSConnection, HTTPException
from urllib.parse import urlsplit


def verify(url, output, files):
    """Read only locally determined paths. Never follow redirects or server links."""
    address = urlsplit(url)
    if (address.scheme not in ('http','https') or not address.hostname or
            address.username is not None or address.query or address.fragment):
        raise ValueError('Use the HTTP(S) preview root without credentials, a query or a fragment')
    prefix = address.path.rstrip('/')+'/tiles/'
    connect = HTTPSConnection if address.scheme=='https' else HTTPConnection
    client = connect(address.hostname,address.port,timeout=15)
    meshes = size = 0
    try:
        for path in files:
            key = path.relative_to(output).as_posix()
            local = path.read_bytes()
            # Ask for the stored representation, including already compressed meshes.
            client.request('GET',prefix+key,headers={'Cache-Control':'no-cache','Accept-Encoding':'identity'})
            with client.getresponse() as response:
                if response.status != 200:
                    raise ValueError(f"Preview returned HTTP {response.status} for {key}")
                # Reject truncated or oversized replies without buffering an error page.
                if (response.length not in (None,len(local)) or
                        response.read(len(local)+1) != local):
                    raise ValueError(f"Preview differs from the release at {key}")
            if path.suffix=='.bkm':
                meshes += 1
                size += len(local)
    except (HTTPException,OSError) as exc:
        raise ValueError(f"Could not check {key} in the preview: {exc}") from exc
    finally:
        client.close()
    print(f"Preview matches · {len(files)} files · {meshes} meshes · {size:,} compressed mesh bytes")
