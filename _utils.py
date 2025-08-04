import requests

from config import API_PATH

class InternalUtils:
    @staticmethod
    def __make_url(*args):
        _url = args[0]
        for arg in args[1:]:
            if _url.endswith("/"):
                _url = _url + arg[1:] if arg.startswith("/") else _url + arg
            else:
                _url = _url + arg if arg.startswith("/") else _url + "/" + arg
        return _url
    
    @staticmethod
    def _make_url(route: str):
        return InternalUtils.__make_url(API_PATH, route)

    @staticmethod
    def _get_req(route: str, headers={}, **kwargs):
        _url = InternalUtils._make_url(route)
        _resp = requests.get(_url, params=kwargs, headers=headers)
        return _resp

    @staticmethod
    def _post_req(route: str, headers={}, **kwargs):
        _url = InternalUtils._make_url(route)
        _resp = requests.post(_url, headers=headers, json=kwargs)
        return _resp
    
    @staticmethod
    def _deal_resp(resp: requests.Response):
        status_code = resp.status_code
        if status_code != 200:
            return {}
        return resp.json()
    
class Utils:
    @staticmethod
    def get_req(route: str, headers={}, **kwarg):
        _resp = InternalUtils._get_req(route, headers, **kwarg)
        resp = InternalUtils._deal_resp(_resp)
        return resp
    
    @staticmethod
    def post_req(route: str, headers={}, **kwarg):
        _resp = InternalUtils._post_req(route, headers, **kwarg)
        resp = InternalUtils._deal_resp(_resp)
        return resp