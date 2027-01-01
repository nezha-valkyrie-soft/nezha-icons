"""NezhaIcons glyph set D: health (20) + transport (20).

Original geometric stroke paths on a 24x24 grid. Each value is the ``d``
attribute of a single SVG <path>, rendered with fill="none",
stroke="#fff", stroke-width="2.1", stroke-linecap="round",
stroke-linejoin="round". Every glyph is a distinct, recognizable
silhouette; none reuses another glyph in this set.
"""

GLYPHS_D = {
    # --- health ---
    # medical cross inside a circle badge
    "health-cross": "M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17Z"
                    "M12 8v8M8 12h8",
    # heart with an ECG pulse line across it
    "health-heart": "M12 20.3C7 16.8 4 13.8 4 10.2A4.4 4.4 0 0 1 12 6.6"
                    "a4.4 4.4 0 0 1 8 3.6c0 3.6-3 6.6-8 10.1Z"
                    "M6.5 12h3l1.2-2.5 1.8 4 1.2-1.5h3.8",
    # diagonal capsule with a split band
    "health-pill": "M10 19 19 10a3.54 3.54 0 0 0-5-5L5 14a3.54 3.54 0 0 0 5 5Z"
                   "M9.5 9.5l5 5M7.5 16.5h.01",
    # doctor bust with stethoscope and chestpiece
    "health-doctor": "M12 10.8a3.8 3.8 0 1 0 0-7.6 3.8 3.8 0 0 0 0 7.6Z"
                     "M4.5 21c1-4.2 4-6.2 7.5-6.2s6.5 2 7.5 6.2"
                     "M8.8 13.8v2a3.2 3.2 0 0 0 6.4 0v-2"
                     "M8.8 13.8H7M15.2 13.8h1.8",
    "health-hospital": "M6 21V7h12v14M3.5 21h17M9.5 7V3.5h5V7"
                       "M12 9v4M10 11h4M10 21v-4h4v4"
                       "M8.5 15h.01M15.5 15h.01",
    # small house-shaped clinic with a cross
    "health-clinic": "M4 11 12 4l8 7M6 9.5V20h12V9.5M12 12v5M9.5 14.5h5"
                     "M12 11v5M9.5 13.5h5M4 20h16",
    # thermometer with scale ticks and bulb
    "health-thermo": "M10 3.8a2 2 0 0 1 4 0v8.7a4.6 4.6 0 1 1-4 0Z"
                     "M14 7h2.5M14 10h2.5M12 8v8.2"
                     "M12 18.4a1.7 1.7 0 1 0 0-3.4 1.7 1.7 0 0 0 0 3.4Z",
    # syringe: plunger top-right, needle bottom-left
    "health-vaccine": "M14 6l4 4-8 8-4-4Z"
                      "M8 16 3.5 20.5M16 8l3.5-3.5M17.8 3.4l2.8 2.8"
                      "M12 10l2 2M10 12l2 2",
    # Erlenmeyer flask with liquid line and bubbles
    "health-lab": "M10 3h4M10.5 3v5L5 18a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18"
                  "l-5.5-10V3M7.5 15h9"
                  "M10.5 18h.01M14 17.2h.01M12.3 19.3h.01",
    # blood droplet with a shine curve
    "health-blood": "M12 3.5s6 6.2 6 10.5a6 6 0 0 1-12 0C6 9.7 12 3.5 12 3.5Z"
                    "M9.2 13.5a3.2 3.2 0 0 0 1.8 3.3",
    # two brain hemispheres with inner folds
    "health-brain": "M12 5.5A3.8 3.8 0 0 0 5 7.6 4.2 4.2 0 0 0 4.6 14"
                    " 4 4 0 0 0 9 18.5V20h3V5.5Z"
                    "M12 5.5A3.8 3.8 0 0 1 19 7.6 4.2 4.2 0 0 1 19.4 14"
                    " 4 4 0 0 1 15 18.5V20h-3"
                    "M8 10c1.2-1 2.5.8 1.5 2M16 10c-1.2-1-2.5.8-1.5 2"
                    "M8.5 15c1 .8 2-.5 3 .3M15.5 15c-1 .8-2-.5-3 .3",
    # eye with iris, pupil and lashes
    "health-eye": "M2.8 12S6.2 5.8 12 5.8 21.2 12 21.2 12 17.8 18.2 12 18.2"
                  " 2.8 12 2.8 12Z"
                  "M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM12 12h.01"
                  "M6 6.5 4.8 4.8M12 5.8V3.8M18 6.5l1.2-1.7",
    # molar tooth with a shine
    "health-tooth": "M7.5 4.5C5 4.5 3.8 6.3 4.2 9c.3 2 1 3.2 1.4 5.2"
                    " .3 1.8.6 5.3 2.2 5.3 1.5 0 1.3-4.2 4.2-4.2"
                    "s2.7 4.2 4.2 4.2c1.6 0 1.9-3.5 2.2-5.3"
                    " .4-2 1.1-3.2 1.4-5.2.4-2.7-.8-4.5-3.3-4.5"
                    "-1.8 0-2.6 1-4.5 1s-2.7-1-4.5-1Z"
                    "M7.5 8c.8-.7 2-.8 3-.3",
    # diagonal bone with four knobbly ends
    "health-bone": "M6.8 13.8 13.8 6.8l3.4 3.4-7 7z"
                   "M7.6 15.2a2.4 2.4 0 1 0-4.8 0 2.4 2.4 0 0 0 4.8 0Z"
                   "M11.2 18.8a2.4 2.4 0 1 0-4.8 0 2.4 2.4 0 0 0 4.8 0Z"
                   "M17.6 5.2a2.4 2.4 0 1 0-4.8 0 2.4 2.4 0 0 0 4.8 0Z"
                   "M21.2 8.8a2.4 2.4 0 1 0-4.8 0 2.4 2.4 0 0 0 4.8 0Z"
                   "M6.9 13.5 13.5 6.9M10.5 17.1l6.6-6.6",
    # ambulance van in profile with cross and roof light
    "health-ambulance": "M3 17V7h11v10M14 10h3.5L21 13.5V17"
                        "M3 17h2M9 17h6M19 17h2"
                        "M9 19.5a2 2 0 1 0-4 0 2 2 0 0 0 4 0Z"
                        "M19 19.5a2 2 0 1 0-4 0 2 2 0 0 0 4 0Z"
                        "M8.5 9v5M6 11.5h5M7 7V5h3v2"
                        "M15.5 11.5h1.8l1.7 2h-3.5Z",
    # face mask with pleats and ear loops
    "health-mask": "M5 9.5h14l-1.2 7A3 3 0 0 1 14.8 19H9.2"
                   "a3 3 0 0 1-3-2.5Z"
                   "M6.2 13h11.6M6.8 16h10.4"
                   "M5 10C2.8 9 2.5 5.5 5 4.8M19 10c2.2-1 2.5-4.5 0-5.2"
                   "M8 9.5c1.5-1 6.5-1 8 0",
    # vitamin jar with ribbed cap and plus label
    "health-vitamin": "M9 3h6v3.5H9ZM11 3v3.5M13 3v3.5"
                      "M8 6.5h8l1.5 2.5V19a2 2 0 0 1-2 2h-7"
                      "a2 2 0 0 1-2-2V9Z"
                      "M6.5 12.5h11v5h-11ZM12 13.8v2.4M10.8 15h2.4",
    # barbell with two plate sizes per side
    "health-fitness": "M3.5 9v6M6.5 6.5v11M17.5 6.5v11M20.5 9v6"
                      "M6.5 12h11",
    # crescent moon with two Z letters
    "health-sleep": "M19.5 14.5A8 8 0 1 1 9.5 4.5a6.5 6.5 0 0 0 10 10Z"
                    "M15 3.5h4l-4 4h4M18.5 10h2.8l-2.8 2.8h2.8",
    # glass of water with wave, straw and bubbles
    "health-water": "M6 4h12l-1.2 15a2 2 0 0 1-2 1.8H9.2"
                    "a2 2 0 0 1-2-1.8Z"
                    "M6.7 10c1.8-1.4 3.5-1.4 5.3 0s3.5 1.4 5.3 0"
                    "M12.8 9.8 15.5 3.8M10 15h.01M13.5 16.5h.01",
    # --- transport ---
    # car seen from the front
    "transport-car": "M6.8 11 8.3 6h7.4L17.2 11"
                     "M4.5 16.5v-3A2.5 2.5 0 0 1 7 11h10"
                     "a2.5 2.5 0 0 1 2.5 2.5v3M4.5 16.5h15"
                     "M6.5 16.5V20M17.5 16.5V20"
                     "M7.5 13.8h.01M16.5 13.8h.01M10 14.8h4",
    # airplane seen from above: fuselage, swept wings, tail fins
    "transport-plane": "M12 3c1.8 2 2.5 5 2.5 8v7L12 20l-2.5-2v-7"
                       "C9.5 8 10.2 5 12 3Z"
                       "M9.5 11 4 15.5v3l5.5-2.5M14.5 11 20 15.5v3l-5.5-2.5"
                       "M10 18.5 7.5 21h3M14 18.5 16.5 21h-3"
                       "M12 7h.01M12 10h.01",
    # train front with pantograph and tracks
    "transport-train": "M6 4h12v12a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2Z"
                       "M6 9h12M12 9v4M9 14.5h.01M15 14.5h.01"
                       "M8.5 18 6 21.5M15.5 18 18 21.5M7.8 20h8.4"
                       "M9 4l3-1.8L15 4",
    # bicycle with frame, seat and handlebar
    "transport-bike": "M9.5 16.5a3.5 3.5 0 1 0-7 0 3.5 3.5 0 0 0 7 0Z"
                      "M21.5 16.5a3.5 3.5 0 1 0-7 0 3.5 3.5 0 0 0 7 0Z"
                      "M6 16.5 10 10h5l3 6.5M10 10l2.5 6.5H6"
                      "M8.5 7.5h3L10 10M15 10l-.8-2.8h2.3M12.5 16.5h.01",
    # bus front with destination sign and mirrors
    "transport-bus": "M5.5 4h13v13a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2Z"
                     "M5.5 10h13M9 6.5h6"
                     "M8.5 14.5h.01M15.5 14.5h.01M10 16.8h4"
                     "M8 19v2M16 19v2M5.5 8H3.5M18.5 8h2",
    # ship with cabin, funnel, hull and waves
    "transport-ship": "M3.5 15h17l-2.2 4.5H6Z"
                     "M7.5 15V10h6v5M14 12V6.5h3V12M5 12h2.5"
                     "M9.5 12.5h.01M11.5 12.5h.01"
                     "M3 21.3c2-1.3 4-1.3 6 0s4 1.3 6 0 4-1.3 6 0",
    "transport-taxi": "M6.5 12l2-4.5h5.5L16 12M11.5 7.5V12"
                     "M3.5 19v-3L5.5 12h13l2 4v3h-1.3"
                     "M3.5 19h2.1M9.4 19h5.7"
                     "M9.4 19.3a1.9 1.9 0 1 0-3.8 0 1.9 1.9 0 0 0 3.8 0Z"
                     "M18.9 19.3a1.9 1.9 0 1 0-3.8 0 1.9 1.9 0 0 0 3.8 0Z"
                     "M9.8 7.5V5h3.4v2.5M10.9 6.2h.01M12.4 6.2h.01"
                     "M8 16.5v-3.7h3.6v3.7",
    "transport-motor": "M9.2 17a3.2 3.2 0 1 0-6.4 0 3.2 3.2 0 0 0 6.4 0Z"
                       "M21.2 17a3.2 3.2 0 1 0-6.4 0 3.2 3.2 0 0 0 6.4 0Z"
                       "M6 17l3.5-5h4l2-3.5M15.5 8.5 17 6h2.5"
                       "M18 17 15.5 8.5M7.5 10.5h4"
                       "M11.5 12c1.8-1.8 4-1.5 5 .5"
                       "M13.8 16.5a1.8 1.8 0 1 0-3.6 0 1.8 1.8 0 0 0 3.6 0Z"
                       "M9 19.5h5",
    # box truck in profile
    "transport-truck": "M3 6h11v10H3ZM14 10h3.8L21 13.5V16h-7"
                       "M3 16h2M9 16h6M19 16h2"
                       "M9 18a2 2 0 1 0-4 0 2 2 0 0 0 4 0Z"
                       "M19 18a2 2 0 1 0-4 0 2 2 0 0 0 4 0Z"
                       "M15.5 11.5h1.7l1.6 2h-3.3ZM6 9.5h5M6 12.5h5",
    # folded map with a location pin
    "transport-map": "M8 4 3.5 6v14L8 18l8 2 4.5-2V4L16 6 8 4Z"
                     "M8 4v14M16 6v14"
                     "M12 14.5s-2.8-2.4-2.8-4.3a2.8 2.8 0 0 1 5.6 0"
                     "c0 1.9-2.8 4.3-2.8 4.3ZM12 10.2h.01",
    # route from a start dot along a curve to a pin
    "transport-route": "M7.5 18.5a2 2 0 1 0-4 0 2 2 0 0 0 4 0Z"
                       "M7.5 18.5c5 0 3-6 7-7.5"
                       "M17 11s-3.5-3-3.5-5.5a3.5 3.5 0 0 1 7 0"
                       "C20.5 8 17 11 17 11ZM17 5.5h.01"
                       "M10 16.5h.01M12 13h.01",
    # fuel pump with display, droplet and hose nozzle
    "transport-fuel": "M5 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16"
                      "M7.5 6h5v4.5h-5Z"
                      "M10 16.8s1.8-1.9 1.8-3.1a1.8 1.8 0 0 0-3.6 0"
                      "c0 1.2 1.8 3.1 1.8 3.1Z"
                      "M15 8l3 2.5V16a2 2 0 0 0 4 0V9.5"
                      "M18 10.5 20.5 8M3.5 21h13",
    # parking sign: rounded square with a P
    "transport-parking": "M6.5 4.5h11a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2h-11"
                         "a2 2 0 0 1-2-2v-11a2 2 0 0 1 2-2Z"
                         "M9.5 17.5v-11h4a3.5 3.5 0 0 1 0 7h-4",
    # ticket stub with side notches, perforation and star
    "transport-ticket": "M4 8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v2"
                        "a2.5 2.5 0 0 0 0 5v2a2 2 0 0 1-2 2H6"
                        "a2 2 0 0 1-2-2v-2a2.5 2.5 0 0 0 0-5Z"
                        "M15 8h.01M15 12h.01M15 16h.01"
                        "M9.5 9.3l1 2 2.2.3-1.6 1.5.4 2.2-2-1-2 1"
                        " .4-2.2-1.6-1.5 2.2-.3Z",
    # compass with needle diamond and cardinal ticks
    "transport-compass": "M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17Z"
                         "M15.5 8.5 13 13l-4.5 2.5L11 11Z"
                         "M12 12h.01M12 5v1.8M12 17.2V19"
                         "M5 12h1.8M17.2 12H19",
    # vertical traffic light with three lamps
    "transport-traffic": "M8.5 2.8h7a1 1 0 0 1 1 1v16.4a1 1 0 0 1-1 1h-7a1 1 0 0 1-1-1V3.8a1 1 0 0 1 1-1Z"
                         "M12 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z"
                         "M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z"
                         "M12 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z"
                         "M12 21.2v1.3M9 22.5h6",
    # suspension bridge over waves
    "transport-bridge": "M3 15h18M7 15V6M17 15V6"
                        "M7 6c3 4 7 4 10 0"
                        "M10 15v-4.8M12 15V9.5M14 15v-4.8"
                        "M5 19c4.5-3 9.5-3 14 0"
                        "M3 21.3c2-1.3 4-1.3 6 0s4 1.3 6 0 4-1.3 6 0",
    # airport control tower with a departing plane and runway
    "transport-airport": "M5.5 8h7l-1 3.5h-5ZM4.5 8h9"
                         "M7.5 11.5 6.8 20h4.4l-.7-8.5"
                         "M7.8 8v3.5M10.2 8v3.5"
                         "M15 8 21.5 3.5l-1.7 6-2-2.3Z"
                         "M3.5 20.5h17M7 20.5h.01M12 20.5h.01M17 20.5h.01",
    "transport-station": "M4 9 12 4.5 20 9M6 9v11M18 9v11M4 20h16M6 9h12"
                         "M9.5 20v-5a2.5 2.5 0 0 1 5 0v5"
                         "M12 14a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z"
                         "M12 11v1.2l.9.6",
    # delivery parcel with flap seams and speed lines
    "transport-delivery": "M13 4.5 20.5 8.5v7.5L13 20l-7.5-4V8.5Z"
                          "M5.5 8.5 13 12l7.5-3.5M13 12v8"
                          "M2 7h2.8M2.8 11H5M2 15h2.8",
}
