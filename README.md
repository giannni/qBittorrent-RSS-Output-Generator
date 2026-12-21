# qBittorrent RSS Output Generator
 Quick script to create a readable json format to input to the RSS autodownloading rules for qBittorrent.
```
Name of show input example: Toratsugumi: Tsugumi Project

Save path input example: /data/media/anime/Shows/Toratsugumi Tsugumi Project/Season 01

Must contain input example: Toratsugumi Tsugumi Project
```

**Output Example:**

```
"Toratsugumi: Tsugumi Project": {
        "addPaused": null,
        "affectedFeeds": [
            "https://nyaa.si/?page=rss&u=Judas"
        ],
        "assignedCategory": "Anime",
        "enabled": true,
        "episodeFilter": "",
        "ignoreDays": 0,
        "lastMatch": "",
        "mustContain": "Toratsugumi Tsugumi Project",
        "mustNotContain": "*720 | *360 | *480 | *540 | *VRV",
        "previouslyMatchedEpisodes": [],
        "priority": 0,
        "savePath": "/data/media/anime/Shows/Toratsugumi Tsugumi Project/Season 01",
        "smartFilter": false,
        "torrentContentLayout": null,
        "torrentParams": {
            "category": "Anime",
            "download_limit": -1,
            "download_path": "",
            "inactive_seeding_time_limit": -2,
            "operating_mode": "AutoManaged",
            "ratio_limit": -2,
            "save_path": "/data/media/anime/Shows/Toratsugumi Tsugumi Project/Season 01",
            "seed_mode": false,
            "seeding_time_limit": -2,
            "share_limit_action": "Default",
            "share_limits_mode": "Default",
            "ssl_certificate": "",
            "ssl_dh_params": "",
            "ssl_private_key": "",
            "tags": [
                ""
            ],
            "upload_limit": -1,
            "use_auto_tmm": false
        },
        "useRegex": false
    }
```
