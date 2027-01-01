"""NezhaIcons glyph set B: social + media.

Original stroke paths on a 24x24 grid. Each value is a single SVG path
``d`` string, intended to be rendered with ``fill="none"``,
``stroke="#fff"``, ``stroke-width="2.1"``, ``stroke-linecap="round"``
and ``stroke-linejoin="round"``.
"""

GLYPHS_B = {
    # --- Social -------------------------------------------------------
    # Two overlapping speech bubbles (conversation between two people).
    "social-chat": (
        "M11 10V5.5A1.5 1.5 0 0 1 12.5 4h6A1.5 1.5 0 0 1 20 5.5v5"
        "a1.5 1.5 0 0 1-1.5 1.5H14.5"
        "M14.5 12.5V17a1.5 1.5 0 0 1-1.5 1.5H8l-4.5 3v-3H5"
        "A1.5 1.5 0 0 1 3.5 17v-5.5A1.5 1.5 0 0 1 5 10h6"
        "M14 8h3.5M6.5 13.8h5"
    ),
    # Heart outline.
    "social-heart": (
        "M12 20.3C6.4 16.6 3.6 13.4 3.6 9.9A4.55 4.55 0 0 1 12 6.2"
        "a4.55 4.55 0 0 1 8.4 3.7c0 3.5-2.8 6.7-8.4 10.4Z"
    ),
    # Thumbs-up hand with cuff.
    "social-like": (
        "M7 21H4.5a1 1 0 0 1-1-1v-8a1 1 0 0 1 1-1H7v10Z"
        "M7 12.5 11.6 4.6c1.9.2 2.9 1.4 2.7 3.2l-.5 2.7h5.1a2 2 0 0 1 2 2.5"
        "l-1.2 6a2 2 0 0 1-2 1.6H7"
    ),
    # Single speech bubble with text lines (a comment).
    "social-comment": (
        "M21 11.5a8.5 8.5 0 0 1-12.4 7.5L3 21l2-5.6A8.5 8.5 0 1 1 21 11.5Z"
        "M7.5 9.5h9M7.5 13h5.5"
    ),
    # Share graph: three nodes joined by links.
    "social-share": (
        "M17.5 8.5a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z"
        "M6.5 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z"
        "M17.5 21.5a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z"
        "M9.2 10.6l5.6-3.4M9.2 13.4l5.6 3.4"
    ),
    # Person with a plus badge (follow / add person).
    "social-follow": (
        "M10 11.5a3.75 3.75 0 1 0 0-7.5 3.75 3.75 0 0 0 0 7.5Z"
        "M3.5 20.5c.7-3.6 3.3-5.5 6.5-5.5 1.3 0 2.5.3 3.5 1"
        "M18.5 14v7M15 17.5h7"
    ),
    # Group: one person in front, two heads behind.
    "social-group": (
        "M12 12a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z"
        "M6.5 20.5c.5-3.2 2.8-5 5.5-5s5 1.8 5.5 5"
        "M5 10.8a2.8 2.8 0 1 0 0-5.6 2.8 2.8 0 0 0 0 5.6Z"
        "M19 10.8a2.8 2.8 0 1 0 0-5.6 2.8 2.8 0 0 0 0 5.6Z"
        "M1.8 17.8c.4-2.2 1.6-3.5 3.2-3.9M22.2 17.8c-.4-2.2-1.6-3.5-3.2-3.9"
    ),
    # Community: three people arranged in a circle around a centre dot.
    "social-community": (
        "M12 8.2a2.7 2.7 0 1 0 0-5.4 2.7 2.7 0 0 0 0 5.4Z"
        "M7.6 11.4c.4-1.9 2.2-3 4.4-3s4 1.1 4.4 3"
        "M4.8 19.7a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z"
        "M19.2 19.7a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Z"
        "M1.5 21.3c1.2.8 3 .7 4.6-.2M22.5 21.3c-1.2.8-3 .7-4.6-.2"
        "M12 15.2h.01"
    ),
    # Envelope (direct message).
    "social-message": (
        "M3.5 6.5A1.5 1.5 0 0 1 5 5h14a1.5 1.5 0 0 1 1.5 1.5v11"
        "A1.5 1.5 0 0 1 19 19H5a1.5 1.5 0 0 1-1.5-1.5z"
        "M4 7l8 6 8-6"
    ),
    # Telephone handset.
    "social-call": (
        "M5.5 3.5h3.6L10.6 8 8.3 10a13.5 13.5 0 0 0 5.7 5.7l2-2.3 4.5 1.5v3.6"
        "a2 2 0 0 1-2.1 2C10.3 19.9 4.1 13.7 3.5 5.6a2 2 0 0 1 2-2.1Z"
    ),
    # Video call: person on a screen with a camera dot.
    "social-video-call": (
        "M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v9"
        "a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 14.5z"
        "M12 11.2a2.6 2.6 0 1 0 0-5.2 2.6 2.6 0 0 0 0 5.2Z"
        "M7.6 16c.5-2 2.2-3.1 4.4-3.1s3.9 1.1 4.4 3.1"
        "M17.6 7.4h.01M12 16v4M9 20h6"
    ),
    # Profile ID card: photo head plus detail lines.
    "social-profile": (
        "M3.5 5.5A1.5 1.5 0 0 1 5 4h14a1.5 1.5 0 0 1 1.5 1.5v13"
        "A1.5 1.5 0 0 1 19 20H5a1.5 1.5 0 0 1-1.5-1.5z"
        "M9 11a2.6 2.6 0 1 0 0-5.2A2.6 2.6 0 0 0 9 11Z"
        "M5.2 16.8c.5-2 2-3.1 3.8-3.1s3.3 1.1 3.8 3.1"
        "M15.5 9h3M15.5 12.5h3M15.5 16h2"
    ),
    # Friends: two equal people side by side with a small heart above.
    "social-friends": (
        "M8 13.75a3.25 3.25 0 1 0 0-6.5 3.25 3.25 0 0 0 0 6.5Z"
        "M16 13.75a3.25 3.25 0 1 0 0-6.5 3.25 3.25 0 0 0 0 6.5Z"
        "M2.8 20.5c.5-3.2 2.6-5 5.2-5 1.5 0 2.9.6 3.9 1.7"
        "M21.2 20.5c-.5-3.2-2.6-5-5.2-5-1.5 0-2.9.6-3.9 1.7"
        "M12 4.6c-.8-.9-2.3-.5-2.3.6 0 .9 1 1.7 2.3 2.5 1.3-.8 2.3-1.6 2.3-2.5"
        " 0-1.1-1.5-1.5-2.3-.6Z"
    ),
    # At-sign (mention).
    "social-mention": (
        "M15.5 16.5V12a3.5 3.5 0 1 0-3.5 3.5c1.5 0 2.7-.7 3.5-1.8"
        "M15.5 12v3.2c0 1.4 1 2.3 2.3 2.3A4.7 4.7 0 0 0 21 12.8 9 9 0 1 0 12 21"
    ),
    # Hashtag.
    "social-hashtag": (
        "M9.5 3.5 7.5 20.5M16.5 3.5l-2 17M4 8.5h17M3 15.5h17"
    ),
    # Story: dashed ring around a person, plus badge to add.
    "social-story": (
        "M12 3.2a8.8 8.8 0 1 1 0 17.6 8.8 8.8 0 0 1 0-17.6Z"
        "M12 11.8a2.9 2.9 0 1 0 0-5.8 2.9 2.9 0 0 0 0 5.8Z"
        "M7 17.6c.6-2.3 2.6-3.6 5-3.6 1.2 0 2.3.3 3.2 1"
        "M18.8 15.8v5.4M16.1 18.5h5.4"
    ),
    # Live broadcast: centre dot with radiating arcs on both sides.
    "social-live": (
        "M12 12.6h.01"
        "M9.2 9.8a3.4 3.4 0 0 0 0 4.4M14.8 9.8a3.4 3.4 0 0 1 0 4.4"
        "M6.4 7a7.4 7.4 0 0 0 0 10M17.6 7a7.4 7.4 0 0 1 0 10"
        "M3.8 4.4a11.2 11.2 0 0 0 0 15.2M20.2 4.4a11.2 11.2 0 0 1 0 15.2"
    ),
    # Post card: image header over caption lines.
    "social-post": (
        "M5 3.5h14A1.5 1.5 0 0 1 20.5 5v14a1.5 1.5 0 0 1-1.5 1.5H5"
        "A1.5 1.5 0 0 1 3.5 19V5A1.5 1.5 0 0 1 5 3.5Z"
        "M3.5 13.5h17M7 10.5 10 7l2.5 2.5L15 7l2.5 3.5"
        "M7 17h6M16.8 17h.01"
    ),
    # Reaction: smiling face with heart-shaped eyes.
    "social-reaction": (
        "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Z"
        "M8.3 15.2a5 5 0 0 0 7.4 0"
        "M8.6 10.4c-.6-.7-1.9-.4-1.9.6 0 .7.9 1.4 1.9 2.1 1-.7 1.9-1.4 1.9-2.1"
        " 0-1-1.3-1.3-1.9-.6Z"
        "M15.4 10.4c-.6-.7-1.9-.4-1.9.6 0 .7.9 1.4 1.9 2.1 1-.7 1.9-1.4 1.9-2.1"
        " 0-1-1.3-1.3-1.9-.6Z"
    ),
    # Bell with a notification badge dot.
    "social-notification": (
        "M6.5 16.5v-5a5.5 5.5 0 0 1 11 0v5l1.4 2.8H5.1z"
        "M10.2 21a2 2 0 0 0 3.6 0"
        "M18.8 7.4a2.4 2.4 0 1 0 0-4.8 2.4 2.4 0 0 0 0 4.8Z"
        "M18.8 5h.01"
    ),
    # --- Media --------------------------------------------------------
    # Camera body with viewfinder bump, lens and flash dot.
    "media-camera": (
        "M4 8.5A1.5 1.5 0 0 1 5.5 7h2l1.8-2.5h5.4L16.5 7h2"
        "A1.5 1.5 0 0 1 20 8.5v9A1.5 1.5 0 0 1 18.5 19h-13"
        "A1.5 1.5 0 0 1 4 17.5z"
        "M12 16.3a3.4 3.4 0 1 0 0-6.8 3.4 3.4 0 0 0 0 6.8Z"
        "M17.6 10.4h.01"
    ),
    # Image frame with mountains and sun.
    "media-image": (
        "M4.5 4.5h15A1.5 1.5 0 0 1 21 6v12a1.5 1.5 0 0 1-1.5 1.5h-15"
        "A1.5 1.5 0 0 1 3 18V6a1.5 1.5 0 0 1 1.5-1.5Z"
        "M3.5 17l5-5.5 3.5 3.8 3-3.3 5.5 5"
        "M8.2 9.2a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2Z"
    ),
    # Video camera: body plus lens wedge.
    "media-video": (
        "M3.5 7.5A1.5 1.5 0 0 1 5 6h8a1.5 1.5 0 0 1 1.5 1.5v9"
        "A1.5 1.5 0 0 1 13 18H5a1.5 1.5 0 0 1-1.5-1.5z"
        "M14.5 10.8l6-3.3v9l-6-3.3"
        "M7 10h.01M10.5 10h.01"
    ),
    # Beamed pair of music notes.
    "media-music": (
        "M9 18.5V6l11-2.2V16"
        "M9 18.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"
        "M20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"
        "M9 9.5 20 7.3"
    ),
    # Play triangle inside a circle.
    "media-play": (
        "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Z"
        "M10 8.2l6 3.8-6 3.8z"
    ),
    # Two pause bars.
    "media-pause": "M8 5v14M16 5v14",
    # Microphone capsule on a stand.
    "media-mic": (
        "M12 14.5a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v5.5a3 3 0 0 0 3 3Z"
        "M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3.5M8.5 21.5h7"
    ),
    # Loudspeaker cabinet with woofer and tweeter.
    "media-speaker": (
        "M7 3.5h10A1.5 1.5 0 0 1 18.5 5v14a1.5 1.5 0 0 1-1.5 1.5H7"
        "A1.5 1.5 0 0 1 5.5 19V5A1.5 1.5 0 0 1 7 3.5Z"
        "M12 16.8a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4Z"
        "M12 8a1.4 1.4 0 1 0 0-2.8A1.4 1.4 0 0 0 12 8Z"
        "M12 15.4h.01"
    ),
    # Headphones: headband with two ear cups.
    "media-headphones": (
        "M4.5 15.5V13a7.5 7.5 0 0 1 15 0v2.5"
        "M4.5 13.5h2.8v6H5.8a1.8 1.8 0 0 1-1.8-1.8v-2.9a1.3 1.3 0 0 1 .5-1.3Z"
        "M19.5 13.5h-2.8v6h1.5a1.8 1.8 0 0 0 1.8-1.8v-2.9a1.3 1.3 0 0 0-.5-1.3Z"
    ),
    # Gallery: two stacked photo frames.
    "media-gallery": (
        "M8.5 8.5h10A1.5 1.5 0 0 1 20 10v8.5a1.5 1.5 0 0 1-1.5 1.5h-10"
        "A1.5 1.5 0 0 1 7 18.5V10A1.5 1.5 0 0 1 8.5 8.5Z"
        "M7 15.5H5.5A1.5 1.5 0 0 1 4 14V5.5A1.5 1.5 0 0 1 5.5 4H14"
        "a1.5 1.5 0 0 1 1.5 1.5V7"
        "M7.5 17.5l3.5-4 2.8 3 2.2-2.3 3.5 3.3"
        "M10 11.8h.01"
    ),
    # Film strip with sprocket holes.
    "media-film": (
        "M7 3.5h10A1.5 1.5 0 0 1 18.5 5v14a1.5 1.5 0 0 1-1.5 1.5H7"
        "A1.5 1.5 0 0 1 5.5 19V5A1.5 1.5 0 0 1 7 3.5Z"
        "M9.5 3.5v17M14.5 3.5v17"
        "M5.5 8h4M5.5 12h4M5.5 16h4M14.5 8h4M14.5 12h4M14.5 16h4"
    ),
    # Podcast: microphone ringed by broadcast arcs.
    "media-podcast": (
        "M12 13.5a2.6 2.6 0 0 0 2.6-2.6V7.6a2.6 2.6 0 0 0-5.2 0v3.3"
        "A2.6 2.6 0 0 0 12 13.5Z"
        "M8.2 11.2a3.9 3.9 0 0 0 7.6 0M12 15.1v2.6"
        "M5.6 8.6a8.6 8.6 0 0 0 0 8M18.4 8.6a8.6 8.6 0 0 1 0 8"
        "M9.5 20.5h5"
    ),
    # Radio set with antenna, tuning dial and speaker grille.
    "media-radio": (
        "M4.5 10h15A1.5 1.5 0 0 1 21 11.5v7A1.5 1.5 0 0 1 19.5 20h-15"
        "A1.5 1.5 0 0 1 3 18.5v-7A1.5 1.5 0 0 1 4.5 10Z"
        "M6.5 10l9-6.5M15.5 3.5h.01"
        "M8.3 17.3a2.3 2.3 0 1 0 0-4.6 2.3 2.3 0 0 0 0 4.6Z"
        "M14 13.5h4.5M14 16.5h4.5"
    ),
    # Television with rabbit-ear antenna and stand.
    "media-tv": (
        "M4.5 8h15A1.5 1.5 0 0 1 21 9.5v8A1.5 1.5 0 0 1 19.5 19h-15"
        "A1.5 1.5 0 0 1 3 17.5v-8A1.5 1.5 0 0 1 4.5 8Z"
        "M12 8 6.5 3M12 8l5.5-5"
        "M9 21.5h6M12 19v2.5"
        "M10.3 11l4.2 2.5-4.2 2.5z"
    ),
    # Stream: screen with play mark and signal arcs above.
    "media-stream": (
        "M4.5 9.5h12A1.5 1.5 0 0 1 18 11v6.5a1.5 1.5 0 0 1-1.5 1.5h-12"
        "A1.5 1.5 0 0 1 3 17.5V11A1.5 1.5 0 0 1 4.5 9.5Z"
        "M9.3 12.3l4 2.2-4 2.2z"
        "M15.5 6.2a4.6 4.6 0 0 1 3.3 3.3M15.5 3.4a8.4 8.4 0 0 1 6 6"
        "M10.5 19v2.5M7.5 21.5h6"
    ),
    # Record: outer ring with a solid-feeling inner circle.
    "media-record": (
        "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Z"
        "M12 15.8a3.8 3.8 0 1 0 0-7.6 3.8 3.8 0 0 0 0 7.6Z"
    ),
    # Volume: megaphone cone with sound arcs.
    "media-volume": (
        "M4 10v4h3.5L14 19V5l-6.5 5z"
        "M16.8 9.5a3.8 3.8 0 0 1 0 5M19.3 7a7.4 7.4 0 0 1 0 10"
    ),
    # Playlist: track lines with a play marker.
    "media-playlist": (
        "M10.5 6H21M10.5 12H21M10.5 18H21"
        "M3.5 3.8l4.5 2.7-4.5 2.7z"
        "M4.5 12h.01M4.5 18h.01"
    ),
    # Album: vinyl disc sliding out of its sleeve.
    "media-album": (
        "M3.5 6.5A1.5 1.5 0 0 1 5 5h8v14H5a1.5 1.5 0 0 1-1.5-1.5z"
        "M13 8.2a5.4 5.4 0 1 1 0 7.6"
        "M16.8 13.8a1.8 1.8 0 1 0 0-3.6 1.8 1.8 0 0 0 0 3.6Z"
        "M6.5 9.5h4M6.5 13h4"
    ),
    # Subtitles: screen with two caption lines and CC ticks.
    "media-subtitle": (
        "M4.5 5.5h15A1.5 1.5 0 0 1 21 7v10a1.5 1.5 0 0 1-1.5 1.5h-15"
        "A1.5 1.5 0 0 1 3 17V7A1.5 1.5 0 0 1 4.5 5.5Z"
        "M6.5 12.5h5M14 12.5h3.5M8 16h8"
        "M6.5 9h.01M17.5 9h.01"
    ),
}
