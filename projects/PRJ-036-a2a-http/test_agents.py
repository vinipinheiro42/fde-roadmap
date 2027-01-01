import threading

from agents import send, start


def test_two_http_agents_answer_the_same_task():
    servers = start()
    threads = [threading.Thread(target=s.serve_forever, daemon=True) for s in servers]
    for thread in threads:
        thread.start()
    try:
        attend = send(servers[0].server_address[1], "t1")
        collect = send(servers[1].server_address[1], "t1")
        assert attend["artifact"]["status"] == "UNDER_REVIEW"
        assert collect["artifact"]["overdue"] is True
    finally:
        for server in servers:
            server.shutdown()
