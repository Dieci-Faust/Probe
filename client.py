import time
import urllib.error
import urllib.request
def ping(settings):
    current = settings["source"][settings["active_source"]]
    url = current["base_url"].rstrip("/") + "/v1/models"
    headers = {
        "Authorization" : "Bearer " + current["api_key"],
    }
    req = urllib.request.Request(url,headers=headers,method="GET")
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req,timeout=settings["wait_second"]) as resp:
            elapsed_ms = round((time.perf_counter() - start)*1000,1)
            return{
                "ok":True,
                "status": resp.status,
                "elapsed_ms": elapsed_ms,
                "error": None,
            }
    except urllib.error.HTTPError as e:
        elapsed_ms = round((time.perf_counter()-start)*1000,1)
        return{
            "ok":False,
            "status": e.code,
            "elapsed_ms": elapsed_ms,
            "error": str(e.reason),
        }
    except TimeoutError:
        elapsed_ms = round((time.perf_counter()-start)*1000,1)
        return{
            "ok":False,
            "status": None,
            "elapsed_ms": elapsed_ms,
            "error" : "request timeout",
        }
    except urllib.error.URLError as e:
        elapsed_ms = round((time.perf_counter()-start)*1000,1)
        err_message = "request timeout"if isinstance(e.reason,TimeoutError) else str(e.reason)
        return{
            "ok":False,
            "status": None,
            "elapsed_ms": elapsed_ms,
            "error": err_message,
        }