"""machine-universe -- standard octabam with GRANULAR and DRUMMER on the machine list, NEIGHBOR LINK for long effect chains, and USB MIDI TRACKS."""
from dataclasses import replace

from remix import registry

BASE = registry.remix("octabam")
# CX OSC is not a MACHINES client yet and conflicts with it; MACHINE ARP needs CX OSC's row chain.
_DROP = ("CX OSC", "MACHINE ARP")
_ADD = ("MACHINES", "GRANULAR", "DRUMMER", "NEIGHBOR LINK", "USB MIDI TRACKS")
REMIX = replace(
    BASE,
    name="machine-universe",
    image_name="UNIVERSE",
    family="mods",
    modules=tuple(k for k in BASE.modules if k not in _DROP) + _ADD,
    settings={k: v for k, v in BASE.settings.items() if k[0] != "ilia.cxosc"},
    evidence=(),
    # two synth machines a Part, GRANULAR counted too: the ColdFire has no room for more (README.md, Limits)
    machine_cap=(2, ("WAVE CF", "OCTA303", "GRANULAR")),
    doc="A sound-design remix: standard octabam with GRANULAR and DRUMMER beside OCTA303 and WAVE on the machine list, "
        "the LFO modules (LFO WAVES, SLOW LFO, LFO PHASE SMOOTH), SPECTRUM, CHARACTER, MODULATION and SHATTER, and "
        "NEIGHBOR LINK for effect chains across tracks, and USB MIDI TRACKS to drive visuals from the trigs. CX OSC and MACHINE ARP are left out.",
)
