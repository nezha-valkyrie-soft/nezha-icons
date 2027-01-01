"""NezhaIcons glyph set F: food (20) + sport (20).

Original geometric stroke paths on a 24x24 grid. Render each value as:
<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.1"
     stroke-linecap="round" stroke-linejoin="round"><path d="..."/></svg>
"""

GLYPHS_F = {
    # --- food ---
    # Tapered mug on a saucer, handle right, two steam curls.
    'food-coffee': 'M6 10h11l-1.2 8.2a2 2 0 0 1-2 1.8H9.2a2 2 0 0 1-2-1.8zM17 11.5h1.3a2.7 2.7 0 0 1 0 5.4H16.4M4 21.5h15M8.8 3.5c.9 1.2-.9 1.9 0 3.2M13 3.5c.9 1.2-.9 1.9 0 3.2',
    # Domed rice mound with grain marks over a footed bowl.
    'food-rice': 'M5.5 12.5a6.8 5.2 0 0 1 13 0M3.5 12.5h17l-1.6 5.6a2.5 2.5 0 0 1-2.4 1.9h-9a2.5 2.5 0 0 1-2.4-1.9zM9 21.5h6M9.3 9.6l1.4 1M13.8 8.6l1.2 1.2M11.7 11l1.5.6',
    # Chopsticks lifting wavy noodles from a bowl.
    'food-noodle': 'M4 14.5h16a8 6 0 0 1-16 0zM8 20.5h8M9 14.5c-.8-2 .8-2.6 0-4.6M12.5 14.5c-.8-2 .8-2.6 0-4.6M16 14.5c-.8-2 .8-2.6 0-4.6M10.5 5.5 20 3M12 8.2 20.8 6.2',
    # Bread loaf with three diagonal slashes.
    'food-bread': 'M4.5 10.5a4 4 0 0 1 3-3.9C8.7 5.4 10.2 5 12 5s3.3.4 4.5 1.6a4 4 0 0 1 3 3.9c0 1.6-.8 2.8-2 3.5V19H6.5v-5c-1.2-.7-2-1.9-2-3.5zM8.8 9.5l1.7 2M12.2 9l1.7 2M15.6 9.5l1.4 1.7',
    # Two-tier cake, icing drips, one candle with flame.
    'food-cake': 'M12 2.8c.8.9.8 1.8 0 2.6-.8-.8-.8-1.7 0-2.6zM12 5.4v2.6M7 15V10.5h10V15M4.5 20.5V15h15v5.5M4.5 20.5h15M7 12.8c1.7 1.2 3.3 1.2 5 0s3.3-1.2 5 0M4.5 17.8c2.5 1.4 5 1.4 7.5 0s5-1.4 7.5 0',
    # Apple with stem and leaf.
    'food-fruit': 'M12 8c-1.2-1.3-3.2-1.8-4.8-.8C4.9 8.6 4.4 12 5.6 15.4c1 2.9 2.9 5.1 4.5 5.1.7 0 1.2-.3 1.9-.3s1.2.3 1.9.3c1.6 0 3.5-2.2 4.5-5.1 1.2-3.4.7-6.8-1.6-8.2-1.6-1-3.6-.5-4.8.8zM12 8c0-2 .8-3.5 2.5-4.5M12.4 5.6C14 3.9 16.4 3.4 18.5 4c-.3 2.2-1.7 4-3.8 4.6',
    # Carrot with leafy top and root lines.
    'food-vegetable': 'M14.5 9.5c1.8 1.8 1.6 4.3-.3 6.8-1.9 2.5-5.4 4.7-9.2 5.2.5-3.8 2.7-7.3 5.2-9.2 2.5-1.9 5-2.1 4.3-2.8zM14.8 9.2c-.4-2.2.5-4.4 2.7-5.7.7 2.4-.2 4.8-2 6.2M15.6 10c2-.9 4.3-.8 6.2.5-1.7 1.8-4.2 2.2-6.4 1.3M9 15.5l2.2.6M11.8 12.7l2 .5',
    # Steak cut: rounded slab with a centre bone/fat oval.
    'food-meat': 'M15.5 3.5c3.4.6 5.6 3.4 5.4 6.8-.2 3.9-3.2 6.7-7 6.7-1 0-2-.2-2.9-.6l-3.4 3.4M7.6 19.8a2.3 2.3 0 1 0 3.2 3.2 2.3 2.3 0 0 0-3.2-3.2Zm0 0 3.4-3.4M10.8 12.8c.8-2.6 3-4.4 5.7-4.6',
    # Fish facing left, tail right, gill and eye.
    'food-fish': 'M3 12c2.8-3.6 6.3-5.5 10-5.5 2.2 0 4.2.7 5.8 2L21.5 6v12l-2.7-2.5c-1.6 1.3-3.6 2-5.8 2-3.7 0-7.2-1.9-10-5.5zM8 9.8a4.8 4.8 0 0 0 0 4.4M6 10.8h.01M12.5 15.8c1.4.6 3 .4 4.3-.5',
    # Soda cup with bent straw and lid.
    'food-drink': 'M7 8h10l-1.3 11.2a2 2 0 0 1-2 1.8h-3.4a2 2 0 0 1-2-1.8zM6 8h12M13.5 8 15.5 3h3M8.2 13.5h7.6M10.8 17.2h.01M14 15.8h.01',
    # Teapot: spout left, handle right, lid knob.
    'food-tea': 'M8.5 10.5H16a5.5 5.5 0 0 1-.6 9.5H9.6A5.5 5.5 0 0 1 8.5 10.5zM8.8 12.5 4 9.5l1.9 4.3M16 11.8h1.6a3.2 3.2 0 0 1 0 6.4h-2.1M9.7 10.5c.4-1.6 1.4-2.5 2.8-2.5s2.4.9 2.8 2.5M12.5 8V6.2M11 5.2h3',
    # Milk bottle with cap and label band.
    'food-milk': 'M10 3h4M10.3 3v3.2c0 .8-.4 1.5-1.1 2C8.3 8.9 7.8 9.8 7.8 11v8.5A1.5 1.5 0 0 0 9.3 21h5.4a1.5 1.5 0 0 0 1.5-1.5V11c0-1.2-.5-2.1-1.4-2.8-.7-.5-1.1-1.2-1.1-2V3M7.8 14h8.4M7.8 17.5h8.4',
    # Fried egg: wobbly white, round yolk.
    'food-egg': 'M12 3.8c1.8 0 3.2.8 4.3 2 2.5.3 4.4 2.3 4.4 4.9 0 1.2-.4 2.3-1.1 3.2.3 3.1-2.2 5.7-5.4 5.9-1.6.1-3-.5-4.1-1.5-3 .5-5.8-1.7-6-4.7-.1-1.5.5-2.9 1.5-3.9C5.3 6.9 6.9 5.2 9 4.9c.8-.7 1.9-1.1 3-1.1ZM12 15.2a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4Z',
    # Cheese wedge with holes.
    'food-cheese': 'M3.5 16 20.5 5.5V17.5a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2zM3.5 16h17M10 14.1a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2ZM15.8 11.3a1.3 1.3 0 1 0 0-2.6 1.3 1.3 0 0 0 0 2.6ZM12 18.2h.01',
    # Pizza slice: crust arc, dripping cheese, pepperoni.
    'food-pizza': 'M4 6.5a13 13 0 0 1 16 0L13.2 20a1.8 1.8 0 0 1-2.4 0zM4.8 9.3a11 11 0 0 1 14.4 0M10 11.6a1.6 1.6 0 1 0 0-3.2 1.6 1.6 0 0 0 0 3.2ZM15.3 13.4a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3ZM11.8 16.6h.01',
    # Burger: domed top bun, lettuce wave, patty, bottom bun.
    'food-burger': 'M5 10a7 5.5 0 0 1 14 0zM4 13c1.7 1.5 3.3 1.5 5 0s3.3-1.5 5 0 3.3 1.5 5 0M5 16.5h14M5.5 19.5h13a1.8 1.8 0 0 1-1.8 1.8H7.3A1.8 1.8 0 0 1 5.5 19.5zM9 7.8h.01M12.5 6.8h.01M15.5 8h.01',
    # Soup bowl with spoon resting in it and steam.
    'food-soup': 'M3.5 13h17a8.5 6.5 0 0 1-17 0zM8.5 19.8h7M6 13c1.8-1.1 4-1.6 6-1.6M15.5 11.2 18.8 5a1.9 1.9 0 1 1 2.4 2.4l-4.4 5.3M8 8.5c.9-1.2-.9-1.9 0-3.2',
    # Ice-cream: two scoops, cherry, cross-hatched cone.
    'food-dessert': 'M8 11a4.2 4.2 0 0 1 8 0M6.2 14a3.4 3.4 0 0 1 5.8-2 3.4 3.4 0 0 1 5.8 2L13.5 21a1.8 1.8 0 0 1-3 0zM8.5 16.8l5 1.6M15.5 16.8l-5 1.6M13.8 5.6a1.9 1.9 0 1 0 0-3.8 1.9 1.9 0 0 0 0 3.8ZM13.8 3.8c.6-1 1.6-1.6 2.8-1.8',
    # Chili pepper: curved tapered body, stem.
    'food-spice': 'M15.5 7.5c2.8 2.2 3.4 5.8 1.9 9-1.7 3.5-5.8 5.3-10.4 4.9 3.8-1.2 6.4-3.3 7.6-6.2.9-2.2.7-4.6-.4-6.7M13.9 8.7c-1-1.8-.8-4 .7-5.7 1.5 1.4 1.9 3.6 1.1 5.5M14.6 3c1.2-.7 2.7-.8 4-.2M10.5 16.6c1.8-.7 3.2-2 4-3.8',
    # Serving cloche: dome, knob, tray line.
    'food-restaurant': 'M4.5 16.5a7.5 7.5 0 0 1 15 0M3 16.5h18M3 20h18M12 9V7M10.2 5.2a1.8 1.8 0 1 0 3.6 0 1.8 1.8 0 0 0-3.6 0ZM7.8 12.2a4.6 4.6 0 0 1 2.4-2.2',

    # --- sport ---
    # Generic beach ball: circle with three curved panels.
    'sport-ball': 'M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17ZM12 3.5c-3.4 2.8-5 6.3-4.4 10.2.4 2.7 2 5 4.4 6.8M12 3.5c3.4 2.8 5 6.3 4.4 10.2-.4 2.7-2 5-4.4 6.8M4.2 8.8c2.6 1.3 5.2 2 7.8 2s5.2-.7 7.8-2',
    # Trophy cup with side handles, star, stem and base.
    'sport-trophy': 'M7.5 4h9v4.5a4.5 4.5 0 0 1-9 0zM7.5 5.5H5a2.8 2.8 0 0 0 2.9 3.4M16.5 5.5H19a2.8 2.8 0 0 1-2.9 3.4M12 13v3.5M9.5 20h5M10 16.5h4v3.5h-4zM12 6.2l.7 1.5 1.6.2-1.2 1.1.3 1.6-1.4-.8-1.4.8.3-1.6-1.2-1.1 1.6-.2z',
    # Medal on a V ribbon, star inside the disc.
    'sport-medal': 'M8 3l4 6.5L16 3M5.5 3h5M13.5 3h5M12 20.5a5.5 5.5 0 1 0 0-11 5.5 5.5 0 0 0 0 11ZM12 12.6l.9 1.9 2.1.3-1.5 1.4.4 2.1-1.9-1-1.9 1 .4-2.1-1.5-1.4 2.1-.3z',
    # Runner: head, leaning torso, split arms and legs.
    'sport-run': 'M15.5 6.2a2.1 2.1 0 1 0 0-4.2 2.1 2.1 0 0 0 0 4.2ZM13.8 8.2 10.5 12l3 3-1 5.5M10.5 12 6.8 14.5M13.5 15l4.2 1.8 1 3.7M12.8 9.3l3.7 1.4 3-1.2M11.6 10.6 8 9.3 5.5 11',
    # Swimmer: head, reaching arm, body line, two waves.
    'sport-swim': 'M7 10.5a2.3 2.3 0 1 0 0-4.6 2.3 2.3 0 0 0 0 4.6ZM9.5 9.5 14 6l4.5 1.5M9 12.5c3-1.6 6.5-2 10-1.2M3 16.5c1.8-1.6 3.7-1.6 5.5 0s3.7 1.6 5.5 0 3.7-1.6 5.5 0M3 20.5c1.8-1.6 3.7-1.6 5.5 0s3.7 1.6 5.5 0 3.7-1.6 5.5 0',
    # Cyclist over two wheels.
    'sport-cycle': 'M6 19.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM18 19.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM6 16l3.8-5.5h4.7L18 16M9.8 10.5 8.6 16h5.9M14.5 10.5l1.8-2.8M14.8 5.8a1.9 1.9 0 1 0 0-3.8 1.9 1.9 0 0 0 0 3.8ZM13.5 7.5 11 10.2M16.3 7.7l-1.8 2.8',
    # Barbell with stacked plates on both ends.
    'sport-gym': 'M2.5 12h19M6 7.5v9M3.8 9.5v5M18 7.5v9M20.2 9.5v5M8.5 10v4M15.5 10v4',
    # Seated lotus pose: head, torso, arms to knees, crossed legs.
    'sport-yoga': 'M12 7a2.4 2.4 0 1 0 0-4.8A2.4 2.4 0 0 0 12 7ZM12 7.5v5M12 10l-5.5 3.5M12 10l5.5 3.5M4 18.5c2.7-2.2 5.4-3 8-3s5.3.8 8 3c-2.7 1.7-5.4 2.5-8 2.5s-5.3-.8-8-2.5zM8.5 17.8c1.2.9 2.3 1.4 3.5 1.4s2.3-.5 3.5-1.4',
    # Boxing glove with thumb and cuff.
    'sport-boxing': 'M7 14V8.5a5.5 5.5 0 0 1 11 0V11c1.7.5 2.8 2 2.8 3.8 0 2.1-1.7 3.7-3.8 3.7H16v2.7H7zM7 17.5h9M16.8 11.4c-1.6-.1-2.9 1-3.2 2.6M11 5.2c1.5.3 2.7 1.3 3.3 2.7',
    # Soccer ball: centre pentagon with seams to the rim.
    'sport-football': 'M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17ZM12 8.2l3.3 2.4-1.3 3.9h-4L8.7 10.6zM12 8.2V4.2M15.3 10.6l3.8-1.2M14 14.5l2.3 3.2M10 14.5l-2.3 3.2M8.7 10.6 4.9 9.4',
    # Basketball: circle, cross seams, side curves.
    'sport-basket': 'M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17ZM3.5 12h17M12 3.5v17M6 5.8c2.2 2 3.3 4.1 3.3 6.2s-1.1 4.2-3.3 6.2M18 5.8c-2.2 2-3.3 4.1-3.3 6.2s1.1 4.2 3.3 6.2',
    # Tennis racket with string grid and a ball.
    'sport-tennis': 'M16.8 3.6c2.8 1 4.4 3.6 4 6.6-.4 3.2-2.6 5.6-5.6 6.2-2.9.6-5.7-.8-7-3.4-1.2-2.5-.7-5.6 1.3-7.6 1.9-1.9 4.7-2.6 7.3-1.8zM11.5 6.2c2.4 2.4 3.9 5.4 4.4 8.8M18.6 6.8c-2.6 2.2-5.8 3.4-9.2 3.6M12.8 16.2 8.2 20.8M15.2 16.4l-4.6 4.6M18.8 20.8a2.4 2.4 0 1 0 0-4.8 2.4 2.4 0 0 0 0 4.8ZM17.2 17.2c1.1.9 2.2 1.3 3.3 1.3',
    # Shuttlecock: cork base, flared feather skirt.
    'sport-badminton': 'M9 20a3 2 0 0 0 6 0v-2H9zM9.5 18 5 5.5M12 18V4.5M14.5 18 19 5.5M5 5.5c2.3 1.3 4.7 2 7 2s4.7-.7 7-2M7.3 11.8c1.6.8 3.1 1.2 4.7 1.2s3.1-.4 4.7-1.2',
    # Volleyball: circle with three sweeping panel curves.
    'sport-volley': 'M12 20.5a8.5 8.5 0 1 0 0-17 8.5 8.5 0 0 0 0 17ZM4.6 7.5c3.4.4 6.2 2 8.2 4.7 1.8 2.4 2.7 5.2 2.7 8.3M8 4.2c-.6 3.4.2 6.7 2.4 9.6 1.9 2.6 4.6 4.4 7.9 5.2M19.8 9.5c-3.2-.3-6.1.5-8.7 2.4',
    # Golf flag in the hole, ball beside it, ground line.
    'sport-golf': 'M9 21V4M9 4.5c2.8-1.4 5.7-1.4 8.5 0-2.8 1.4-5.7 1.4-8.5 0zM4 21h16M15.8 19.2a1.9 1.9 0 1 0 0-3.8 1.9 1.9 0 0 0 0 3.8ZM6.5 18.5c.8.6 1.7.9 2.5.9',
    # Climbing peak with dashed route and summit flag.
    'sport-climb': 'M3 20 9.5 7l3.5 5 2.5-3.5L21 20zM9.5 7V3.5M9.5 3.8c1.6-.8 3.2-.8 4.8 0-1.6.8-3.2.8-4.8 0zM7 16.5h.01M9.8 14h.01M11 11.5h.01M14.5 16.8h.01M16.8 14.8h.01',
    # Crossed skis with upturned tips and two poles.
    'sport-ski': 'M5 5l11 14.5M19 5 8 19.5M5 5c-1.2-.6-1.6-1.8-1.2-3M19 5c1.2-.6 1.6-1.8 1.2-3M13.8 20.8h4.4M5.8 20.8h4.4M7.5 9 4 20M16.5 9 20 20M4 20h2.2M17.8 20H20',
    # Surfboard standing on a wave.
    'sport-surf': 'M16.8 3.2c1.2 4.8-.6 10.6-4.4 15.2-1.8 2.2-4 2.6-5.2 1.4S6 15.4 7.8 11C9.6 6.6 13.2 3.8 16.8 3.2zM15.8 5.2c-2.8 3.8-5.4 8-7.4 12.6M3 21.5c1.8-1.5 3.7-1.5 5.5 0s3.7 1.5 5.5 0 3.7-1.5 5.5 0',
    # Archery target with an arrow in the centre.
    'sport-archery': 'M10.5 20.5a8 8 0 1 0 0-16 8 8 0 0 0 0 16ZM10.5 16.5a4 4 0 1 0 0-8 4 4 0 0 0 0 8ZM10.5 12.5 20 3M20 3h-4.2M20 3v4.2M16.8 6.2l1.8 1.8',
    # Chess knight in profile on a base.
    'sport-chess': 'M7 21v-2.5h10V21M5.5 21h13M8.5 18.5v-2c0-2.5 1.2-4.6 3.2-6L8 8.2c-.3-.8.4-1.6 1.2-1.4l1.8.4L12.3 4l1.5 2.3c2.2 1.2 3.5 3.5 3.5 6.2v6M11 9.5h.01M13.8 13.8c1.2.2 2.4-.2 3.3-1',
}
