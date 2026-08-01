import subprocess
import obspython as obs

text_box = ""
previous_text = ""

def script_description():
    return "This will update a text box to a now playing\nMade by CoolGuyWithAPen"

def script_properties():
    props = obs.obs_properties_create()
    obs.obs_properties_add_text(props, "text_box", "Text Box ID", obs.OBS_TEXT_DEFAULT)
    return props

def script_defaults(settings):
    obs.obs_data_set_default_string(settings, "text_box", "box-1")

def script_update(settings):
    global text_box
    text_box = obs.obs_data_get_string(settings, "text_box")

def script_load(settings):
    obs.timer_add(update_now_playing, 1000)

def script_unload():
    obs.timer_remove(update_now_playing)

def get_song_name():
    try:
        name = subprocess.check_output(['/opt/homebrew/bin/nowplaying-cli', 'get', 'title'], text=True).strip()
        return name
    except:
        return "none"

def get_song_artist():
    try:
        artist = subprocess.check_output(['/opt/homebrew/bin/nowplaying-cli', 'get', 'artist'], text=True).strip()
        return artist
    except:
        return "none"

def set_text_source(source_name, new_text):
    source = obs.obs_get_source_by_name(source_name)
    if source is None:
        return

    settings = obs.obs_data_create()
    obs.obs_data_set_string(settings, "text", new_text)
    obs.obs_source_update(source, settings)

    obs.obs_data_release(settings)
    obs.obs_source_release(source)

def update_now_playing():
    global previous_text
    global text_box
    songname = get_song_name()
    songartist = get_song_artist()
    if songname != "none" and songartist != "none":
        text = f"Playing {songname}, by {songartist}"
    else:
        text = "Nothing's playing"
    if previous_text != text:
        print(text)
        previous_text = text
        set_text_source(text_box, text)