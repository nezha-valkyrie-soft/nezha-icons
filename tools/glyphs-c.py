"""NezhaIcons glyph set C: finance + education.

Original geometric stroke paths on a 24x24 grid.
Render with: fill="none" stroke="#fff" stroke-width="2.1"
stroke-linecap="round" stroke-linejoin="round".
Each icon carries a distinguishing motif so no two glyphs in the
set (or their silhouettes) are interchangeable.
"""

GLYPHS_C = {
    # --- finance -------------------------------------------------------
    # Bifold wallet: card peeking from the top slot, flap pocket + stud.
    "finance-wallet": "M4 8.5h14.5a2 2 0 0 1 2 2v6.5a2 2 0 0 1-2 2H4zM4 8.5V6A2.5 2.5 0 0 1 6.5 3.5H17M20.5 12h-4a2.2 2.2 0 0 0 0 4.4h4M17.8 14.2h.01",
    # Payment card: magnetic stripe + chip + number dashes.
    "finance-card": "M3 6.5h18v11H3zM3 10h18M6 13.8h3.6v2.7H6zM13 15.2h5",
    # Bank: pediment with oculus, four columns, stepped base.
    "finance-bank": "M3 9.5 12 4l9 5.5M4.5 9.5h15M12 7.4h.01M6 12.5v5M10 12.5v5M14 12.5v5M18 12.5v5M3.5 17.5h17M4 20.5h16",
    # Single banknote: centre medallion with a currency stroke, corner marks.
    "finance-money": "M3 7h18v10H3zM12 15.2a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4ZM12 9.9v4.2M6 10h.01M18 14h.01",
    # Till receipt: narrow slip, zig-zag tear-off bottom, item lines.
    "finance-receipt": "M6.5 3h11v18l-1.8-1.4L14 21l-2-1.4L10 21l-1.7-1.4L6.5 21zM9.5 7.5h5M9.5 11h5M9.5 14.5h3",
    # Invoice: A4 sheet, folded corner, amount rows, paid stamp.
    "finance-invoice": "M6 3h8l4 4v14H6zM14 3v4h4M9 9h6M9 12.5h3M14.5 12.5h1M9 16h3M16.3 18.6a2.1 2.1 0 1 0 0-4.2 2.1 2.1 0 0 0 0 4.2Z",
    # Percent sign, large and unboxed.
    "finance-percent": "M19 5 5 19M7.5 10a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm9 10a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z",
    # Bar chart: axes with four bars of uneven height.
    "finance-chart": "M4 4v16h16M7.5 17v-4M11.5 17V8M15.5 17v-6.5M19 17V6.5",
    # Trend: rising polyline with arrowhead, no axes or bars.
    "finance-trend": "M3.5 18.5 8.5 12.5l3.5 3L19 7M14.5 7H19v4.5",
    # Salary: pay envelope with a coin rising out of it.
    "finance-salary": "M3.5 10.5h17V20h-17zM4 11l5.5 3.8M20 11l-5.5 3.8M12 10a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4ZM12 5.5v3.1",
    # Tax: official form headed by a band, percent worked in the body.
    "finance-tax": "M6 3.5h12v17H6zM6 7.5h12M15.5 10.5 8.8 17.2M9.8 13a1.8 1.8 0 1 0 0-3.6 1.8 1.8 0 0 0 0 3.6Zm4.6 5.4a1.8 1.8 0 1 0 0-3.6 1.8 1.8 0 0 0 0 3.6Z",
    # Loan: coin with a down-arrow dropping into an open receiving tray.
    "finance-loan": "M12 9.5a4 4 0 1 0 0-8 4 4 0 0 0 0 8ZM12 4v5M9.8 7 12 9.2 14.2 7M4 13.5c2.5 3.8 5.2 5.7 8 5.7s5.5-1.9 8-5.7M4 13.5V10.5M20 13.5V10.5",
    # Saving: piggy bank, coin over the slot, snout, ear-side eye, legs, tail.
    "finance-saving": "M12 6.4a2.2 2.2 0 1 0 0-4.4 2.2 2.2 0 0 0 0 4.4ZM9.5 8.4h5M4.5 13.5a7.5 5 0 1 0 15 0 7.5 5 0 1 0-15 0ZM19.3 15.1a1.7 1.7 0 1 0 0-3.4 1.7 1.7 0 0 0 0 3.4ZM16.3 12.2h.01M8 18.2V20M15.5 18.2V20M4.8 11.2C3.5 10.2 3.8 8.4 5.1 8",
    # Invest: sprout with two leaves growing out of a pot.
    "finance-invest": "M12 16.5V11M12 13c0-3-2.2-5-5.5-5 0 3.3 2 5.5 5.5 5ZM12 10.5c0-3 2.2-5 5.5-5 0 3.3-2 5.5-5.5 5ZM6.8 16.5h10.4l-1.3 4.5H8.1z",
    # Budget: pie chart with one slice pulled out of the whole.
    "finance-budget": "M10.5 13.5h7.5A7.5 7.5 0 1 1 10.5 6zM13.5 10.5V3A7.5 7.5 0 0 1 21 10.5z",
    # Payment: phone checkout, ticked coin on screen, home bar.
    "finance-payment": "M7.5 3h9v18h-9zM10.5 18.5h3M12 14.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Zm-1.6-3.5 1.2 1.2 2-2.2",
    # Transfer: two opposed horizontal arrows (money out / money in).
    "finance-transfer": "M4 8h13m0 0-3.5-3.5M17 8l-3.5 3.5M20 16H7m0 0 3.5-3.5M7 16l3.5 3.5",
    # QR pay: three finder squares, modules, coin badge bottom-right.
    "finance-qr-pay": "M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM7 7h.01M17 7h.01M7 17h.01M14 14h.01M17.5 20.5a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM17.5 16.3v2.4",
    # Cash: stack of two offset banknotes, medallion on the front note.
    "finance-cash": "M3.5 10h14v9h-14zM6.5 10V7h14v9h-3M10.5 17a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM6 12.5h.01M15 16.5h.01",
    # Audit: ledger sheet inspected by a magnifier holding a tick.
    "finance-audit": "M6 3h9l3 3v8.5M15 3v3h3M6 3v18h6.5M9 8h6M9 11.5h6M9 15h2.5M16.8 20.3a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Zm2.6-.6 2 2M15.3 16.8l1.1 1.1 2-2.2",
    # --- education -----------------------------------------------------
    # Book: open spread, curved pages, centre spine, text curves.
    "education-book": "M12 6.5C10 4.8 7 4.3 4 5v13.5c3-.7 6-.2 8 1.5 2-1.7 5-2.2 8-1.5V5c-3-.7-6-.2-8 1.5Zm0 0V20M7 9c1.5-.3 3 0 4 .8M17 9c-1.5-.3-3 0-4 .8",
    # Graduation cap: mortarboard, head band, tassel with bead.
    "education-cap": "m12 4.5 10 4.2-10 4.2L2 8.7zM6.5 11v4.8c0 1.6 2.5 2.7 5.5 2.7s5.5-1.1 5.5-2.7V11M22 8.7v5.8M22 17.6h.01",
    # School: flagged roof, facade, door, windows, ground step.
    "education-school": "M12 3v3.2M12 3l4.2 1.3L12 5.6M4 10.5 12 6.2l8 4.3M6 10.5V20M18 10.5V20M3.5 20.5h17M10 20v-4.5h4V20M8.5 13h.01M15.5 13h.01",
    # Class: blackboard on an easel, chalk lines, three legs.
    "education-class": "M3.5 5h17v11h-17zM7 9h6M7 12h9M8 16l-1.5 4.5M16 16l1.5 4.5M12 16v4.5",
    # Exam: answer sheet, folded corner, ticked options with answer lines.
    "education-exam": "M6 3h9l3 3v15H6zM15 3v3h3M8.8 9.2l1.2 1.2 2.3-2.6M14.5 9.5h2M8.8 14.2l1.2 1.2 2.3-2.6M14.5 14.5h2M9 18.5h7",
    # Grade: medal with a big A and ribbon tails.
    "education-grade": "M12 15.5a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13Zm-2.8-3.5L12 6l2.8 6M10.2 10.5h3.6M8.5 14.8 7 20.5l3-1.6 2 1.8 2-1.8 3 1.6-1.5-5.7",
    # Library: bookshelf frame, upright spines, one leaning book.
    "education-library": "M4.5 3.5h15M4.5 3.5v17M19.5 3.5v17M4.5 20.5h15M7.5 20.5V10h2.8v10.5M10.3 20.5V8h3v12.5M13.3 20.5v-8.8l2.8-.7 1.9 9.5",
    # Teacher: bust with eyes and a necktie.
    "education-teacher": "M12 11a3.8 3.8 0 1 0 0-7.6 3.8 3.8 0 0 0 0 7.6ZM5 20.5c.8-3.8 3.4-5.7 7-5.7s6.2 1.9 7 5.7M9.8 7.2h.01M14.2 7.2h.01M12 14.8l-1.3 2L12 20l1.3-3.2z",
    # Student: bust with backpack straps holding a book in front.
    "education-student": "M12 10.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM6 21v-3.5A5 5 0 0 1 11 12.5h2a5 5 0 0 1 5 5V21M8.5 13.8v2.7M15.5 13.8v2.7M9 16.5h6V21H9zM12 16.5V21",
    # Course: online lesson on a monitor, play triangle, stand.
    "education-course": "M4 5h16v11H4zM10.5 8l5 3-5 3zM9 20h6M12 16v4",
    # Lesson: closed textbook, spine, bookmark ribbon, title lines.
    "education-lesson": "M6 3.5h12v17H6zM9.5 3.5v17M13 3.5V9l2-1.5 2 1.5V3.5M11.8 14h4.2M11.8 17h3",
    # Homework: house with an open book for a door.
    "education-homework": "M3.5 10.5 12 3.5l8.5 7M6 8.8V20h12V8.8M9 20v-5.5a3 3 0 0 1 6 0V20M15.5 12.5l3.5-3.5 1.8 1.8-3.5 3.5H15.5z",
    # Certificate: landscape diploma, text lines, seal with ribbon tails.
    "education-certificate": "M3.5 5h17v13h-17zM7 9h7M7 12.5h5M16.5 16.6a2.8 2.8 0 1 0 0-5.6 2.8 2.8 0 0 0 0 5.6Zm-1.5 2.2L14 21l2.5-1.3L19 21l-1-2.2",
    # Research: microscope — diagonal tube, stage, curved arm, base.
    "education-research": "M15 3l3.5 2-4 7-3.5-2zM12.8 13.2 11 16M4.5 16.5h12M6 20.5h14M10 16.5v4M18.5 8.5a7 7 0 0 1-5 11",
    # Science: Erlenmeyer flask, liquid line, rising bubbles.
    "education-science": "M10 3h4M11 3v5.5L5.5 18a2 2 0 0 0 1.8 3h9.4a2 2 0 0 0 1.8-3L13 8.5V3M8.2 15h7.6M10.5 18h.01M14 17h.01M12.2 13.2h.01",
    # Math: calculator, display, keypad dots, equals bar.
    "education-math": "M6.5 3h11v18h-11zM9.5 7h5M9.5 11.5h.01M12 11.5h.01M14.5 11.5h.01M9.5 15h.01M12 15h.01M14.5 15h.01M9.5 18.5h5",
    # Language: two speech bubbles, letter A in the front one.
    "education-language": "M3.5 8h12v9H8l-4.5 3.5zM15.5 8V5h5v8h-2M8 14l1.8-4 1.8 4M8.7 12.5h2.2M18 9.5h.01",
    # History: hourglass with settled sand.
    "education-history": "M7 3.5h10M7 20.5h10M8.5 3.5c0 5 7 5 7 8.5s-7 3.5-7 8.5M15.5 3.5c0 5-7 5-7 8.5s7 3.5 7 8.5M10 17.8h4",
    # Art: painter palette, paint dots, thumb hole.
    "education-art": "M12 20.5a8.5 8.5 0 1 1 8.5-8.5c0 2-1.5 3-3.5 3h-2a2.5 2.5 0 0 0-1.8 4.2c.6.7.2 1.8-1.2 1.8ZM8 8h.01M12 6.5h.01M16 8.5h.01M7.5 12.5h.01M10.2 16.8a1.8 1.8 0 1 0 0-3.6 1.8 1.8 0 0 0 0 3.6Z",
    # Sport: soccer ball, centre pentagon, panel seams.
    "education-sport": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18Zm0-12.5 3 2.2-1.1 3.6h-3.8L9 10.7zM12 3v5.5M20.6 8.4 15 10.7M17.6 18.6l-3.7-4.3M6.4 18.6l3.7-4.3M3.4 8.4 9 10.7",
}
