# -*- coding: utf-8 -*-
"""테스트 워크플로(.github/workflows/tests.yml) 전용 네트워크 차단 — 2026-12-11.

PYTHONPATH에 이 폴더를 넣으면 파이썬이 시작할 때 자동으로 읽힌다. 테스트 코드는 고치지 않는다.
localhost 밖으로 나가는 접속(이름 풀이 포함)을 OSError로 막고, 시도한 테스트를 NONET_LOG 파일에
한 줄씩 남긴다. 테스트 대상 코드가 예외를 삼켜 테스트가 그냥 통과해 버릴 수 있으므로, 워크플로가
pytest 뒤에 이 로그가 비어 있는지 따로 확인한다(있으면 실패).
"""
import os
import socket

_LOCAL = {None, "localhost", "127.0.0.1", "::1"}
_orig_connect = socket.socket.connect
_orig_create = socket.create_connection
_orig_getaddrinfo = socket.getaddrinfo


def _blocked(what, target):
    log = os.environ.get("NONET_LOG")
    if log:
        with open(log, "a", encoding="utf-8") as f:
            f.write(f"{os.environ.get('PYTEST_CURRENT_TEST', '?')}\t{what}\t{target}\n")
    raise OSError(f"[nonet] 테스트 중 외부 네트워크 접속 차단: {what} {target}")


def _host(addr):
    return addr[0] if isinstance(addr, tuple) and addr else addr


def _connect(self, addr):
    if self.family == getattr(socket, "AF_UNIX", None) or _host(addr) in _LOCAL:
        return _orig_connect(self, addr)
    _blocked("connect", addr)


def _create_connection(addr, *a, **k):
    if _host(addr) in _LOCAL:
        return _orig_create(addr, *a, **k)
    _blocked("create_connection", addr)


def _getaddrinfo(host, *a, **k):
    if host in _LOCAL:
        return _orig_getaddrinfo(host, *a, **k)
    _blocked("getaddrinfo", host)


socket.socket.connect = _connect
socket.create_connection = _create_connection
socket.getaddrinfo = _getaddrinfo
