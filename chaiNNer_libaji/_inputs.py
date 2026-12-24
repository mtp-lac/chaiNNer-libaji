from __future__ import annotations

import navi
from api import BaseInput
from nodes.properties.inputs import DropDownInput

from ._runtime import LibajiModel


class LibajiModelInput(BaseInput):
    """Input for a loaded libaji model."""

    def __init__(
        self,
        label: str = "libaji Model",
        input_type: navi.ExpressionJson | None = None,
    ):
        base_type = navi.named("OnnxModel", {"subType": navi.literal("libaji")})
        effective_type = (
            base_type if input_type is None else navi.intersect(input_type, base_type)
        )
        super().__init__(effective_type, label)
        self.associated_type = LibajiModel

    def enforce(self, value: object) -> LibajiModel:
        assert isinstance(value, LibajiModel), "Expected a LibajiModel instance"
        return value


def LibajiBackendDropdown(include_default: bool = True) -> DropDownInput[str]:
    options = []
    if include_default:
        options.append({"option": "Use Settings Default", "value": "default"})
    options.extend(
        [
            {"option": "Auto", "value": "auto"},
            {"option": "TensorRT-RTX", "value": "tensorrt_rtx"},
            {"option": "TensorRT", "value": "tensorrt"},
            {"option": "CUDA (Native Kernels)", "value": "cuda"},
            {"option": "DirectML", "value": "directml"},
            {"option": "Vulkan", "value": "vulkan"},
        ]
    )
    return DropDownInput(
        input_type="string",
        label="Backend",
        options=options,
        default_value="default" if include_default else "auto",
        associated_type=str,
    )


def LibajiKernelModeDropdown(include_default: bool = True) -> DropDownInput[str]:
    options = []
    if include_default:
        options.append({"option": "Use Settings Default", "value": "default"})
    options.extend(
        [
            {"option": "Auto (Prefer Native Kernels)", "value": "auto"},
            {"option": "Native Kernels Only", "value": "native_only"},
            {"option": "TensorRT Engine Only", "value": "trt_engine_only"},
        ]
    )
    return DropDownInput(
        input_type="string",
        label="Kernel Mode",
        options=options,
        default_value="default" if include_default else "auto",
        associated_type=str,
    )


def LibajiTilePresetDropdown() -> DropDownInput[int]:
    return DropDownInput(
        input_type="number",
        label="Tile Size",
        options=[
            {"option": "512 px (Default)", "value": 512},
            {"option": "256 px", "value": 256},
            {"option": "384 px", "value": 384},
            {"option": "640 px", "value": 640},
            {"option": "768 px", "value": 768},
            {"option": "1024 px", "value": 1024},
            {"option": "Custom", "value": -1},
        ],
        default_value=512,
        associated_type=int,
    )
