import json
import FreeSimpleGUI as sg

class rssObject:
    def __init__(self, addPaused, affectedFeeds, assignedCategory, enabled, episodeFilter, ignoreDays,
                 lastMatch, mustContain, mustNotContain, previouslyMatchedEpisodes, priority, savePath, smartFilter,
                 torrentContentLayout, torrentParams, useRegex):
        self.addPaused = addPaused
        self.affectedFeeds = affectedFeeds
        self.assignedCategory = assignedCategory
        self.enabled = enabled
        self.episodeFilter = episodeFilter
        self.ignoreDays = ignoreDays
        self.lastMatch = lastMatch
        self.mustContain = mustContain
        self.mustNotContain = mustNotContain
        self.previouslyMatchedEpisodes = previouslyMatchedEpisodes
        self.priority = priority
        self.savePath = savePath
        self.smartFilter = smartFilter
        self.torrentContentLayout = torrentContentLayout
        self.torrentParams = torrentParams
        self.useRegex = useRegex

class paramsObject:
    def __init__(self, category, download_limit, download_path, inactive_seeding_time_limit, operating_mode, ratio_limit,
                 save_path, seed_mode, seeding_time_limit, share_limit_action, share_limits_mode, ssl_certificate,
                 ssl_dh_params, ssl_private_key, tags, upload_limit, use_auto_tmm):
            self.category = category
            self.download_limit = download_limit
            self.download_path = download_path
            self.inactive_seeding_time_limit = inactive_seeding_time_limit
            self.operating_mode = operating_mode
            self.ratio_limit = ratio_limit
            self.save_path = save_path
            self.seed_mode = seed_mode
            self.seeding_time_limit = seeding_time_limit
            self.share_limit_action = share_limit_action
            self.share_limits_mode = share_limits_mode
            self.ssl_certificate = ssl_certificate
            self.ssl_dh_params = ssl_dh_params
            self.ssl_private_key = ssl_private_key
            self.tags = tags
            self.upload_limit = upload_limit
            self.use_auto_tmm = use_auto_tmm

def jsonCreation(showName, savePath, mustContain):
              
    mustNotContain = "*720 | *360 | *480 | *540 | *VRV"
    feeds = ["https://nyaa.si/?page=rss&u=Judas"]

    paramObject = paramsObject("Anime", -1, "", -2, "AutoManaged", -2, savePath, False, -2, "Default", "Default", "", "", "", [""], -1, False)
    # formatted parameters object for nested json
    paramString = json.dumps(paramObject.__dict__)
    paramDict = json.loads(paramString)

    jsonObject = rssObject(None, feeds, "Anime", True, "", 0, "", mustContain, mustNotContain, [], 0, savePath, False, None, "", False)
    # formatted json object for the first part of the json output
    jsonString = json.dumps(jsonObject.__dict__)
    jsonDict = json.loads(jsonString)

    # add the nested parameters object to the main json object
    jsonDict["torrentParams"] = paramDict
    jsonFormatted = json.dumps(jsonDict, indent=4, sort_keys=True)

    # output to our json file
    ourFile = open("rules.json", "w")
    ourFile.write(f'"{showName}": ')
    ourFile.write(jsonFormatted)
    ourFile.close()


if __name__ == '__main__':
    sg.theme('dark grey 9')
    layout = [[sg.Text("Enter Name of Show")], [sg.Input(key='-SHOWNAME-')],
              [sg.Text("Enter Save Path")], [sg.Input(key='-SAVEPATH-')],
              [sg.Text("Enter Must Contain")], [sg.Input(key='-MUSTCONTAIN-')],
              [sg.Text(size=(40, 1), key='-OUTPUT-')], [sg.Button('process'), sg.Button('Quit')]]
     
    window = sg.Window('RSS Generator', layout, resizable=True, font='Lucida', text_justification='left')

    while True:
        event, values = window.read()

        # See if user wants to quit or window was closed
        if event == sg.WINDOW_CLOSED or event == 'Quit':
            break
    
        showName = values['-SHOWNAME-']
        savePath = values['-SAVEPATH-']
        mustContain = values['-MUSTCONTAIN-']

        if event == 'process':
            # call our function to create the csv data and process it to the file
            jsonCreation(showName, savePath, mustContain)

    # close first window
    window.close()