from __future__ import annotations

from dataclasses import dataclass


try:
    import customtkinter as ctk
except Exception as e:  # noqa: BLE001
    ctk = None  # type: ignore[assignment]
    _import_error = e
else:
    _import_error = None


@dataclass(frozen=True)
class WindowSpecs:
    width: int = 900
    height: int = 700
    min_width: int = 600
    min_height: int = 500


class MainWindow:
    """Minimal GUI scaffold.

    The full ModernUI layout is intentionally not implemented here.
    """

    def __init__(self, specs: WindowSpecs | None = None) -> None:
        if ctk is None:
            raise RuntimeError(
                "GUI dependencies not available. Install with `pip install .[ui]` "
                f"and ensure Tk is present. Import error: {_import_error}"
            )

        self.specs = specs or WindowSpecs()
        self.root = ctk.CTk()
        self.root.title("Aura AI Controller")
        self.root.geometry(f"{self.specs.width}x{self.specs.height}")
        self.root.minsize(self.specs.min_width, self.specs.min_height)

        label = ctk.CTkLabel(
            self.root,
            text="Aura AI Controller (alpha scaffold)\nUse the CLI for now.",
            justify="center",
        )
        label.pack(expand=True, fill="both")

    def run(self) -> None:
        self.root.mainloop()
