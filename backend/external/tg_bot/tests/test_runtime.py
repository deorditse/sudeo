import os
import subprocess
import sys
import threading
import time

from telegram_fixture import TOKEN, Fixture


def test_real_polling_against_synthetic_api_and_graceful_shutdown(tmp_path):
    server = Fixture(("127.0.0.1", 0))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    marker = tmp_path / "ready"
    env = {
        **os.environ,
        "TELEGRAM_BOT_TOKEN": TOKEN,
        "SUDEO_BOT_TEST_MODE": "true",
        "SUDEO_BOT_API_ORIGIN": f"http://127.0.0.1:{server.server_port}",
        "SUDEO_BOT_READY_PATH": str(marker),
    }
    process = subprocess.Popen(
        [os.environ.get("SUDEO_BOT_TEST_PYTHON", sys.executable), "-m", "sudeo_bot.runtime"],
        env=env,
        cwd=tmp_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline and process.poll() is None:
            if server.sent and marker.exists():
                break
            time.sleep(0.05)
        assert marker.exists(), "bot never became ready against the synthetic API"
        assert server.sent == [{"chat_id": 42, "text": "Привет всем"}]
        assert "getMe" in server.methods and "getUpdates" in server.methods
        process.terminate()
        stdout, stderr = process.communicate(timeout=10)
        assert process.returncode == 0
        assert TOKEN not in stdout + stderr
        assert not marker.exists()
        assert "deleteWebhook" not in server.methods
    finally:
        if process.poll() is None:
            process.kill()
            process.communicate()
        server.shutdown()
        server.server_close()
        thread.join()


def test_cli_invalid_configuration_is_fixed_error_without_traceback(tmp_path):
    env = {**os.environ, "TELEGRAM_BOT_TOKEN": "synthetic-invalid-private-value"}
    result = subprocess.run(
        [os.environ.get("SUDEO_BOT_TEST_PYTHON", sys.executable), "-m", "sudeo_bot.runtime"],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr == "Invalid bot configuration\n"


def test_failed_initial_get_me_leaves_no_readiness_or_sensitive_output(tmp_path):
    import socket

    with socket.socket() as socket_:
        socket_.bind(("127.0.0.1", 0))
        unused_port = socket_.getsockname()[1]
    ready = tmp_path / "ready"
    ready.write_text("stale")
    env = {
        **os.environ,
        "TELEGRAM_BOT_TOKEN": TOKEN,
        "SUDEO_BOT_TEST_MODE": "true",
        "SUDEO_BOT_API_ORIGIN": f"http://127.0.0.1:{unused_port}",
        "SUDEO_BOT_READY_PATH": str(ready),
    }
    result = subprocess.run(
        [os.environ.get("SUDEO_BOT_TEST_PYTHON", sys.executable), "-m", "sudeo_bot.runtime"],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr == "Bot stopped: runtime failure\n"
    assert not ready.exists()
