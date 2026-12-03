"""Settings captured at the start of one generation job."""
from dataclasses import asdict, dataclass, fields


EXPORT_FORMATS = ("opus", "mp3", "wav")


@dataclass(frozen=True)
class RunOptions:
    export_format: str = "opus"
    trim: bool = True
    loudnorm: bool = True
    duration: bool = True
    text: bool = True
    silence: bool = True
    word_check: bool = True
    gemini: bool = True

    @classmethod
    def parse(cls, values=None):
        if values is None:
            return cls()
        if not isinstance(values, dict) or values.keys() - {f.name for f in fields(cls)}:
            raise ValueError("Unbekannte Laufeinstellungen")
        for key, value in values.items():
            if key == "export_format":
                if value not in EXPORT_FORMATS:
                    raise ValueError("Bitte Opus, MP3 oder WAV als Exportformat auswählen")
            elif type(value) is not bool:
                raise ValueError(f"Ungültiger Schalter: {key}")
        return cls(**values)

    def to_dict(self):
        return asdict(self)
