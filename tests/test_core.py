import os
import tempfile
import pytest

from secure_file_encryption import core


@pytest.fixture
def sample_file(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("hello")
    return str(path)


def test_round_trip(sample_file):
    encrypted = core.encrypt_file(sample_file, password="strongpassword123")
    assert os.path.exists(encrypted)
    decrypted = core.decrypt_file(encrypted, password="strongpassword123")
    assert os.path.exists(decrypted)
    assert open(decrypted, "r").read() == "hello"


def test_wrong_password_raises(sample_file):
    enc = core.encrypt_file(sample_file, password="strongpassword123")
    with pytest.raises(Exception):
        core.decrypt_file(enc, password="wrongpass")


def test_password_strength(sample_file):
    with pytest.raises(ValueError):
        core.encrypt_file(sample_file, password="short")


def test_overwrite_protected(tmp_path):
    # create dummy files
    inp = tmp_path / "a.txt"
    inp.write_text("data")
    out = tmp_path / "a.txt.enc"
    out.write_text("existing")
    with pytest.raises(FileExistsError):
        core.encrypt_file(str(inp), password="longenoughpwd", output_path=str(out))
    # similarly for decrypt
    enc = tmp_path / "b.txt.enc"
    enc.write_text("irrelevant")
    decout = tmp_path / "b.txt"
    decout.write_text("exists")
    with pytest.raises(FileExistsError):
        core.decrypt_file(str(enc), password="longenoughpwd", output_path=str(decout))
