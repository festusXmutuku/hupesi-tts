"""Catalog tests: verify declared models, compatibility flags, and download detection.

No network access. `is_downloaded` is tested by patching `huggingface_hub.hf_hub_download`.
"""
from __future__ import annotations

import subprocess
import sys
from unittest.mock import patch

import pytest

from apps import model_catalog as mc


def test_moi_model_co_id_duy_nhat():
    ids = [s.id for s in mc.MODELS]
    assert len(ids) == len(set(ids))


def test_get_tra_ve_dung_spec_va_none_khi_khong_co():
    supertonic = mc.get(mc.SUPERTONIC_ID)
    assert supertonic is not None
    assert supertonic.sample_rate == 44_100
    assert mc.get("khong-ton-tai") is None


def test_repo_files_phai_co_dung_mot_trong_files_hoac_patterns():
    with pytest.raises(ValueError):
        mc.RepoFiles(repo="r", files=("a",), patterns=("b",))
    with pytest.raises(ValueError):
        mc.RepoFiles(repo="r")


def test_allow_patterns_ghep_subfolder_vao_ten_file():
    src = mc.RepoFiles(repo="r", subfolder="onnx_int8", files=("config.json", "a.onnx"))
    assert src.allow_patterns == ("onnx_int8/config.json", "onnx_int8/a.onnx")


def test_allow_patterns_khong_ghep_gi_khi_khong_co_subfolder():
    src = mc.RepoFiles(repo="r", files=("denoiser.onnx",))
    assert src.allow_patterns == ("denoiser.onnx",)


def test_marker_paths_mac_dinh_bang_allow_patterns_voi_nguon_kieu_files():
    src = mc.RepoFiles(repo="r", subfolder="onnx_int8", files=("config.json",))
    assert src.marker_paths == ("onnx_int8/config.json",)


def test_marker_paths_dung_markers_khi_nguon_kieu_patterns():
    src = mc.RepoFiles(repo="r", patterns=("update/*",), markers=("update/config.json",))
    assert src.marker_paths == ("update/config.json",)


@pytest.mark.parametrize(
    "requires, has_torch, has_cuda, mong_doi",
    [
        ((), False, False, True),
        ((), True, True, True),
        (("torch",), False, False, False),
        (("torch",), True, False, True),
        (("torch", "cuda"), True, False, False),
        (("torch", "cuda"), True, True, True),
        (("torch", "cuda"), False, False, False),
    ],
)
def test_compatible_theo_tung_to_hop(requires, has_torch, has_cuda, mong_doi):
    spec = mc.ModelSpec(
        id="x", name="x", description="x",
        sources=(mc.RepoFiles(repo="r", files=("a",)),),
        requires=requires, approx_bytes=1,
    )
    ok, ly_do = mc.compatible(spec, has_torch=has_torch, has_cuda=has_cuda)
    assert ok is mong_doi
    if mong_doi:
        assert ly_do is None
    else:
        assert ly_do and ly_do.strip()


def test_ly_do_thieu_torch_khac_ly_do_thieu_gpu():
    spec = mc.get(mc.KOKORO_GPU_ID)
    assert spec is not None
    _, thieu_torch = mc.compatible(spec, has_torch=False, has_cuda=False)
    _, thieu_gpu = mc.compatible(spec, has_torch=True, has_cuda=False)
    assert thieu_torch != thieu_gpu
    assert "GPU support" in thieu_torch
    assert ".bat" not in thieu_torch


def test_can_autoinstall_torch_bo_qua_thieu_torch_nhung_van_doi_cuda():
    spec = mc.get(mc.KOKORO_GPU_ID)
    ok, ly_do = mc.compatible(spec, has_torch=False, has_cuda=False, can_autoinstall_torch=True, has_kokoro_deps=True)
    assert ok is False
    assert "NVIDIA GPU" in ly_do

    ok, ly_do = mc.compatible(spec, has_torch=False, has_cuda=True, can_autoinstall_torch=True, has_kokoro_deps=True)
    assert ok is True
    assert ly_do is None


def test_can_autoinstall_torch_mac_dinh_tat_khong_doi_hanh_vi_cu():
    spec = mc.get(mc.KOKORO_GPU_ID)
    ok, _ = mc.compatible(spec, has_torch=False, has_cuda=True)
    assert ok is False


@pytest.mark.parametrize("uv, possible", [(None, False), ("tools/uv.exe", True)])
def test_python_backend_autoinstall_uses_available_installer(uv, possible):
    with patch("apps.gpu_installer.find_uv", return_value=uv):
        assert mc.frozen_gpu_autoinstall_possible() is possible


def test_check_has_physical_nvidia_gpu_khong_nem_loi():
    assert isinstance(mc.check_has_physical_nvidia_gpu(), bool)


def test_is_downloaded_true_khi_moi_marker_resolve_duoc():
    spec = mc.get(mc.SUPERTONIC_ID)
    with patch("huggingface_hub.hf_hub_download", return_value="/cache/x") as m:
        assert mc.is_downloaded(spec) is True
    assert m.called
    assert all(c.kwargs.get("local_files_only") is True for c in m.call_args_list)


def test_is_downloaded_false_khi_mot_marker_thieu():
    spec = mc.get(mc.SUPERTONIC_ID)

    def gia_lap(repo_id, filename, **kw):
        if filename == "config.json":
            raise OSError("thiếu file")
        return "/cache/x"

    with patch("huggingface_hub.hf_hub_download", side_effect=gia_lap):
        assert mc.is_downloaded(spec) is False


def test_catalog_khong_keo_theo_torch():
    ma = (
        "import sys; import apps.model_catalog; "
        "assert 'torch' not in sys.modules, 'model_catalog keo theo torch'; "
        "assert 'onnxruntime' not in sys.modules, 'model_catalog keo theo onnxruntime'"
    )
    r = subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_models_only_include_kokoro_and_supertonic():
    ids = {s.id for s in mc.MODELS}
    assert ids == {mc.SUPERTONIC_ID, mc.KOKORO_ID, mc.KOKORO_GPU_ID}
