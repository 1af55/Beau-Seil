#!/usr/bin/env python
# -*- coding: utf-8 -*-

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove all the broken Honda content between the grid close and the button
# Find the pattern: </div>\n\n        <div style="text-align: center;"> alt="Honda...

# Split at the broken section
if '"> alt="Honda Mazda' in content:
    # Find where it starts
    idx = content.find('"> alt="Honda Mazda')
    if idx > 0:
        # Find the start of this line (the closing div of grid)
        start_idx = content.rfind('\n', 0, idx) + 1
        # Find where the Mitsubishi card starts
        mitsub_idx = content.find('image/a1.jpg', idx)
        # Find the start of the Mitsubishi card div
        card_start = content.rfind('<div class="vehicle-card">', 0, mitsub_idx)
        
        # Remove everything from after grid close to before Mitsubishi card
        before = content[:start_idx]
        after = content[card_start:]
        content = before + '\n            ' + after

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fixed broken HTML!')
