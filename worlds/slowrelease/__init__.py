from worlds.LauncherComponents import Component, components, Type, launch as launch_component

from settings import Bool, Group
from typing import ClassVar
from worlds.AutoWorld import World

def launch_client(*args):
    from .Client import launch
    from CommonClient import gui_enabled
    if not gui_enabled:
        print(args)
    launch_component(launch, name="Slow Release Client", args=args)
components.append(Component("Slow Release Client", "SlowReleaseClient", func=launch_client,
                            component_type=Type.CLIENT, supports_uri=True, game_name=None))

class SlowReleaseSettings(Group):
    class SaveSettings(Bool):
        """ Allow saving command settings to persistent storage. """
    save_settings: SaveSettings | bool = True
class SlowReleaseWorld(World):
    settings: ClassVar[SlowReleaseSettings]
    settings_key = "slow_release"
    game = "Slow Release"
    hidden = True
    item_name_to_id = {}
    location_name_to_id = {}