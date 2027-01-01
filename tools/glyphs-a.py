"""NezhaIcons glyph set A.

Each value is SVG path data designed for a 24x24 grid, intended to be
rendered with fill="none", stroke="white", stroke-width="2.1",
stroke-linecap="round", and stroke-linejoin="round".
"""

GLYPHS_A = {
    # Attendance: clipboard with a completed check mark.
    "attendance-check": (
        "M11 20.6 A8.6 8.6 0 1 0 11 3.4 A8.6 8.6 0 1 0 11 20.6 Z "
        "M11 7.6 V12 L14.6 14.2 "
        "M11 4.6 V6.4 M4.2 12 H6 M17.8 12 H16"
    ),
    # Attendance: wall clock with a hanging knob and hands at four o'clock.
    "attendance-clock": (
        "M9 2.8 H15 M12 2.8 V5 "
        "M12 5 A8 8 0 1 0 12 21 A8 8 0 1 0 12 5 Z "
        "M12 8.8 V13 L15.6 15.2"
    ),
    # Attendance: monthly calendar with binding rings and date dots.
    "attendance-calendar": (
        "M4 5.5 H20 V20.5 H4 Z M4 10 H20 "
        "M8 3 V7 M16 3 V7 "
        "M7.5 14 H7.6 M12 14 H12.1 M16.5 14 H16.6 "
        "M7.5 17.5 H7.6 M12 17.5 H12.1 M16.5 17.5 H16.6"
    ),
    # Attendance: face inside four biometric scan corners.
    "attendance-face": (
        "M8 3.5 H3.5 V8 M16 3.5 H20.5 V8 "
        "M20.5 16 V20.5 H16 M8 20.5 H3.5 V16 "
        "M9 10 H9.1 M15 10 H15.1 "
        "M9 14.8 C10 16.4 14 16.4 15 14.8"
    ),
    # Attendance: nested fingerprint ridges ending in a central whorl.
    "attendance-fingerprint": (
        "M6.2 5.8 C8.2 4.2 15.8 4.2 17.8 5.8 "
        "C19.8 7.6 20.1 11.5 19.4 15 "
        "M4.6 9.8 C4.4 13.8 5 17.2 6.2 19.8 "
        "M8 8.4 C10 6.9 14.2 7 16.1 9 "
        "C17.6 10.6 17.5 14.2 16.4 17.8 "
        "M10.4 11.2 C12 10.1 14.1 11.1 14.1 13.2 V17 "
        "C14.1 19.1 12.6 20.6 10.4 21.2 "
        "M9.6 13.6 V17.2"
    ),
    # Attendance: map pin marking the check-in location.
    "attendance-location": (
        "M12 21.2 C12 21.2 5 15.6 5 9.7 "
        "A7 7 0 1 1 19 9.7 C19 15.6 12 21.2 12 21.2 Z "
        "M12 12.2 A2.6 2.6 0 1 0 12 7 A2.6 2.6 0 1 0 12 12.2 Z"
    ),
    # Attendance: QR code with three finder squares and data modules.
    "attendance-qr": (
        "M3.8 3.8 H10 V10 H3.8 Z M14 3.8 H20.2 V10 H14 Z "
        "M3.8 14 H10 V20.2 H3.8 Z "
        "M6.9 6.9 H7 M17.1 6.9 H17.2 M6.9 17.1 H7 "
        "M14 14 H16.4 V16.4 H14 Z "
        "M19.6 14 H19.7 M14 19.6 H14.1 "
        "M17.2 20.2 V17.8 H20.2"
    ),
    # Attendance: clock paired with an exclamation mark for lateness.
    "attendance-late": (
        "M10.8 4.2 A7.8 7.8 0 1 0 10.8 19.8 "
        "A7.8 7.8 0 1 0 10.8 4.2 Z "
        "M10.8 8.2 V12 L13.8 14 "
        "M19.6 3.2 V9.2 M19.6 12.6 H19.7"
    ),
    # Attendance: person walking toward an exit arrow, for leave.
    "attendance-leave": (
        "M8.8 7.6 A2.6 2.6 0 1 0 8.8 2.4 "
        "A2.6 2.6 0 1 0 8.8 7.6 Z "
        "M8.8 10 V15.8 L5.8 21 M8.8 15.8 L11.8 21 "
        "M8.8 12.2 L12.8 12.2 "
        "M15.2 6.5 H21 M18.2 3.8 L21 6.5 L18.2 9.2"
    ),
    # Attendance: thermometer with temperature ticks, for sick leave.
    "attendance-sick": (
        "M10 3 H14 V13.8 A4.2 4.2 0 1 1 10 13.8 Z "
        "M12 7.5 V15.8 M12 18.2 H12.1 "
        "M14 6.8 H16.8 M14 10.2 H16.8"
    ),
    # Attendance: crescent moon with a plus for extra night hours.
    "attendance-overtime": (
        "M20.2 14.2 C18.2 18.2 13.2 20.2 9.2 18.2 "
        "C5.2 16.2 3.6 11.2 5.6 7.2 "
        "C6.6 5.1 8.7 3.6 11.2 3.1 "
        "C9.1 5.1 8.6 8.2 10.1 11.1 "
        "C11.6 14.1 15.4 15.6 20.2 14.2 Z "
        "M18.2 3.4 V7.8 M16 5.6 H20.4"
    ),
    # Attendance: steaming coffee cup for a rest break.
    "attendance-break": (
        "M4.8 9 H16.8 V15.8 C16.8 18.8 14.8 20.4 10.8 20.4 "
        "C6.8 20.4 4.8 18.8 4.8 15.8 Z "
        "M16.8 11 H18.8 C20.6 11 20.6 15 16.8 15 "
        "M8 3.4 C7 4.9 9 5.4 8 6.9 "
        "M12.6 3.4 C11.6 4.9 13.6 5.4 12.6 6.9"
    ),
    # Attendance: opposing arrows for swapping a shift.
    "attendance-shift": (
        "M3.8 7.8 H17.2 M14.2 4.8 L17.2 7.8 L14.2 10.8 "
        "M20.2 16.2 H6.8 M9.8 13.2 L6.8 16.2 L9.8 19.2"
    ),
    # Attendance: vertical timetable with three timed entries.
    "attendance-schedule": (
        "M6 3.5 V20.5 "
        "M6 7 H6.1 M10 7 H19.5 "
        "M6 12 H6.1 M10 12 H16.5 "
        "M6 17 H6.1 M10 17 H20.5"
    ),
    # Attendance: three summary bars of different heights for a recap.
    "attendance-recap": (
        "M4.8 12.8 H8 V20 H4.8 Z "
        "M10.4 7.8 H13.6 V20 H10.4 Z "
        "M16 14.8 H19.2 V20 H16 Z "
        "M3 20.8 H21"
    ),
    # Attendance: thumbs-up approval gesture.
    "attendance-approve": (
        "M3 11 H7 V21 H3 Z "
        "M7 12 L11 3.6 C12.5 3.6 13 5.1 12.5 7.6 L12 10 "
        "H19.4 C20.7 10 21.2 11 20.9 12.3 L19.7 19 "
        "C19.5 20.2 18.6 21 17.4 21 H7"
    ),
    # Attendance: cross inside a stop-sign octagon for rejection.
    "attendance-reject": (
        "M8.2 3 H15.8 L21 8.2 V15.8 L15.8 21 H8.2 "
        "L3 15.8 V8.2 Z "
        "M9.4 9.4 L14.6 14.6 M14.6 9.4 L9.4 14.6"
    ),
    # Attendance: counterclockwise history arrow around clock hands.
    "attendance-history": (
        "M4.6 7.8 A8.6 8.6 0 1 1 3.6 13.2 "
        "M3.4 3.8 V8.4 H8 "
        "M12 7.8 V12.4 L15.6 14.4"
    ),
    # Attendance: ringing reminder bell with a clapper.
    "attendance-reminder": (
        "M12 3.2 H12.1 "
        "M6.2 16.8 C7.1 15.2 7.6 12.8 7.6 10 "
        "A4.4 4.4 0 0 1 16.4 10 "
        "C16.4 12.8 16.9 15.2 17.8 16.8 Z "
        "M4.4 16.8 H19.6 "
        "M10 19.8 C10.6 21.4 13.4 21.4 14 19.8"
    ),
    # Attendance: report document containing a small bar chart.
    "attendance-report": (
        "M6 3 H15 L19 7 V21 H6 Z M15 3 V7 H19 "
        "M9.4 17.2 V13.6 M12.5 17.2 V10.8 M15.6 17.2 V14.6 "
        "M8.4 17.8 H16.6"
    ),
    # Business: office tower beside a shorter annex, with lit windows.
    "business-building": (
        "M5 21 V4.5 H15 V21 M15 10 H19.5 V21 M3 21 H21.5 "
        "M8 8 H8.1 M12 8 H12.1 M8 12 H8.1 M12 12 H12.1 "
        "M8 16 H8.1 M12 16 H12.1 M17.2 14 H17.3 M17.2 17.5 H17.3"
    ),
    # Business: briefcase with handle, centre seam, and clasp.
    "business-briefcase": (
        "M3 8 H21 V20 H3 Z "
        "M9 8 V6.2 C9 4.6 10.2 3.5 12 3.5 "
        "C13.8 3.5 15 4.6 15 6.2 V8 "
        "M3 13 H21 M10 13 V15.6 H14 V13"
    ),
    # Business: two people seated at a shared meeting table.
    "business-meeting": (
        "M6.5 7.2 A2.5 2.5 0 1 0 6.5 2.2 "
        "A2.5 2.5 0 1 0 6.5 7.2 Z "
        "M17.5 7.2 A2.5 2.5 0 1 0 17.5 2.2 "
        "A2.5 2.5 0 1 0 17.5 7.2 Z "
        "M3 11.2 C3.2 9.2 9.8 9.2 10 11.2 "
        "M14 11.2 C14.2 9.2 20.8 9.2 21 11.2 "
        "M2.8 14 H21.2 M6 14 V20.5 M18 14 V20.5 M6 17.4 H18"
    ),
    # Business: contract document with text lines and a signature.
    "business-contract": (
        "M6 3 H15.8 L19.2 6.4 V21 H6 Z "
        "M15.8 3 V6.4 H19.2 "
        "M9 9.8 H16.2 M9 13.2 H14 "
        "M8.8 18.2 C10.2 15.6 11.8 19.6 13.4 17.2 "
        "C14.4 15.8 15.6 17.2 17 17.2"
    ),
    # Business: concentric target struck by an arrow from the corner.
    "business-target": (
        "M12 20.8 A8.8 8.8 0 1 0 12 3.2 "
        "A8.8 8.8 0 1 0 12 20.8 Z "
        "M12 17.4 A5.4 5.4 0 1 0 12 6.6 "
        "A5.4 5.4 0 1 0 12 17.4 Z "
        "M12 14.1 A2.1 2.1 0 1 0 12 9.9 "
        "A2.1 2.1 0 1 0 12 14.1 Z "
        "M13.8 10.2 L20.6 3.4 M17.2 3.4 H20.6 V6.8"
    ),
    # Business: rising growth line with an arrowhead over chart axes.
    "business-growth": (
        "M4 3.8 V20.2 H20.8 "
        "M7 16.2 L11 11.2 L14 13.6 L19.2 7.2 "
        "M15.6 7.2 H19.2 V10.8"
    ),
    # Business: presentation board on an easel showing a trend line.
    "business-presentation": (
        "M3 3.8 H21 V15 H3 Z "
        "M12 15 V18.2 M7.8 21 L12 18.2 L16.2 21 "
        "M6.8 12 L10.4 8.6 L13.4 10.6 L17.2 6.4"
    ),
    # Business: three-person team, one leader in front of two members.
    "business-team": (
        "M12 10.8 A3.2 3.2 0 1 0 12 4.4 "
        "A3.2 3.2 0 1 0 12 10.8 Z "
        "M5.2 20.4 C6.2 16.8 8.7 15.2 12 15.2 "
        "C15.3 15.2 17.8 16.8 18.8 20.4 "
        "M4.6 12.4 A2.3 2.3 0 1 0 4.6 7.8 "
        "A2.3 2.3 0 1 0 4.6 12.4 Z "
        "M19.4 12.4 A2.3 2.3 0 1 0 19.4 7.8 "
        "A2.3 2.3 0 1 0 19.4 12.4 Z "
        "M2 19.2 C2.3 16.2 3.9 14.7 6.2 14.4 "
        "M22 19.2 C21.7 16.2 20.1 14.7 17.8 14.4"
    ),
    # Business: single client portrait wearing a necktie.
    "business-client": (
        "M12 11 A3.6 3.6 0 1 0 12 3.8 "
        "A3.6 3.6 0 1 0 12 11 Z "
        "M5 21 C6 17.2 8.6 15.6 12 15.6 "
        "C15.4 15.6 18 17.2 19 21 "
        "M10.4 15.9 L12 18.1 L13.6 15.9 M12 18.1 V20.6"
    ),
    # Business: three-column kanban board for project work.
    "business-project": (
        "M3 4 H21 V20 H3 Z M9 4 V20 M15 4 V20 "
        "M5 7.6 H7 M5 11 H7 "
        "M11 7.6 H13 M11 15 H13 "
        "M17 7.6 H19 M17 11 H19"
    ),
    # Business: task checklist with ticked and pending rows.
    "business-task": (
        "M3.5 4.8 H7.2 V8.5 H3.5 Z "
        "M4.4 6.6 L5.3 7.5 L6.9 5.6 M10.2 6.6 H20.5 "
        "M3.5 10.8 H7.2 V14.5 H3.5 Z M10.2 12.6 H20.5 "
        "M4.2 17.6 L5.9 19.3 L8.8 16.2 M11.2 18 H20.5"
    ),
    # Business: hourglass with settled sand for a deadline.
    "business-deadline": (
        "M7 3 H17 V6 C17 9 12 10.4 12 12 "
        "C12 13.6 17 15 17 18 V21 H7 V18 "
        "C7 15 12 13.6 12 12 C12 10.4 7 9 7 6 Z "
        "M9.8 18.6 H14.2"
    ),
    # Business: glowing light bulb with rays for an idea.
    "business-idea": (
        "M12 3.2 A6.4 6.4 0 0 1 15.4 14.4 "
        "C14.7 15.1 14.4 15.9 14.4 16.9 H9.6 "
        "C9.6 15.9 9.3 15.1 8.6 14.4 "
        "A6.4 6.4 0 0 1 12 3.2 Z "
        "M9.6 19.6 H14.4 M10.4 21.4 H13.6 "
        "M12 7.8 V11.8 M10 10 H14 "
        "M4.2 4.8 L5.8 6.4 M19.8 4.8 L18.2 6.4"
    ),
    # Business: two sleeved hands clasped in a handshake.
    "business-handshake": (
        "M3 7 L8 5.4 L12.6 10 L16.2 6.4 L21.2 9 "
        "L17.6 14.6 C15.6 17.1 12.6 17.6 10.1 15.6 "
        "L6.1 12.6 L3 14 Z "
        "M8 5.4 L6.1 12.6 M16.2 6.4 L18.6 11 "
        "M9.6 15.2 L11.6 17.6 M12.7 14.6 L14.7 17.1"
    ),
    # Business: office monitor on a desk with screen content lines.
    "business-office": (
        "M4 4.8 H20 V14.2 H4 Z "
        "M12 14.2 V17.4 M8.2 17.4 H15.8 "
        "M2.8 20.6 H21.2 M12 17.4 V20.6 "
        "M7 8.4 H13.4 M7 11.4 H10.6"
    ),
    # Business: organisation chart, one department over three units.
    "business-department": (
        "M9 3 H15 V8 H9 Z M12 8 V11 "
        "M5 11 H19 M5 11 V14 M12 11 V14 M19 11 V14 "
        "M2.5 14 H7.5 V19.5 H2.5 Z "
        "M9.5 14 H14.5 V19.5 H9.5 Z "
        "M16.5 14 H21.5 V19.5 H16.5 Z"
    ),
    # Business: one branch node splitting toward two branch nodes.
    "business-branch": (
        "M5 14 A2 2 0 1 0 5 10 A2 2 0 1 0 5 14 Z "
        "M19 8 A2 2 0 1 0 19 4 A2 2 0 1 0 19 8 Z "
        "M19 20 A2 2 0 1 0 19 16 A2 2 0 1 0 19 20 Z "
        "M7 12 H11 C14.2 12 14 6 17 6 "
        "M11 12 C14.2 12 14 18 17 18"
    ),
    # Business: manager seated behind a desk with a nameplate.
    "business-manager": (
        "M12 10.4 A3.4 3.4 0 1 0 12 3.6 "
        "A3.4 3.4 0 1 0 12 10.4 Z "
        "M6.2 15.8 C7.2 13.4 16.8 13.4 17.8 15.8 "
        "M3 15.8 H21 V21 H3 Z M9.4 18.4 H14.6"
    ),
    # Business: employee identity badge with portrait and clip.
    "business-employee": (
        "M6 4.2 H18 V21 H6 Z "
        "M10 2.6 H14 V5.6 H10 Z "
        "M12 12.4 A2.5 2.5 0 1 0 12 7.4 "
        "A2.5 2.5 0 1 0 12 12.4 Z "
        "M8.4 18.2 C9.4 15.7 14.6 15.7 15.6 18.2"
    ),
    # Business: two equal partners standing side by side.
    "business-partner": (
        "M8 11 A3 3 0 1 0 8 5 A3 3 0 1 0 8 11 Z "
        "M16 11 A3 3 0 1 0 16 5 A3 3 0 1 0 16 11 Z "
        "M2.6 20.6 C3.6 17.1 5.6 15.6 8 15.6 "
        "C9.5 15.6 10.8 16.3 11.8 17.6 "
        "M21.4 20.6 C20.4 17.1 18.4 15.6 16 15.6 "
        "C14.5 15.6 13.2 16.3 12.2 17.6"
    ),
}
