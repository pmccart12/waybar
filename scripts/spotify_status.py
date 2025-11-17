import dbus
import html

session_bus = dbus.SessionBus()
spotify_bus = session_bus.get_object("org.mpris.MediaPlayer2.spotify",
                                     "/org/mpris/MediaPlayer2")
spotify_properties = dbus.Interface(spotify_bus,
                                    "org.freedesktop.DBus.Properties")
metadata = spotify_properties.Get("org.mpris.MediaPlayer2.Player", "Metadata")

# The property Metadata behaves like a python dict
#for key, value in metadata.items():
  #print(key, value)


artist = metadata['xesam:artist'][0]
title = metadata['xesam:title']
album = metadata['xesam:album']

output = f"{title} - {artist}"
output = html.escape(output)

print(output)
