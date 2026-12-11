"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Aimbot': 'Preset Aimbot on the Battlefield 6 page.',
    'Vehicle List': 'Preset Vehicle List on the Battlefield 6 page.',
    'No Recoil': 'Battlefield 6 entry called No Recoil.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 6pvd-e949
