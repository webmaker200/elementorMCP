"""Services page (3943) hero: use one banner image instead of two.
Removes the container background image (service-banner01.webp, desktop) and shows the image widget
(services-bnner-girl.webp, previously mobile only) on every device: pinned bottom-right at full banner height above 880px,
below the text on phones (its existing mobile widths are kept). Nothing else in the section changes."""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402
PAGE = 3943
data = json.loads(mcp.rest('GET', f'wp/v2/pages/{PAGE}?context=edit&_fields=meta')['meta']['_elementor_data'])
json.dump(data, open(os.path.join(HERE, '..', 'backup', f'services_{PAGE}_{time.strftime("%Y%m%d-%H%M%S")}.json'), 'w'))
hero = data[0]
assert hero['id'] == '5d51526'
s = hero['settings']
s['background_image'] = {'url': '', 'id': '', 'size': '', 'alt': '', 'source': 'library'}
s['custom_css'] = 'selector > .elementor-widget-heading { position: relative; z-index: 1; }'
img = next(e for e in hero['elements'] if e['id'] == 'f659f96')
for k in ('hide_desktop', 'hide_laptop', 'hide_tablet_extra', 'hide_tablet'):
    img['settings'].pop(k, None)
img['settings']['custom_css'] = """@media (min-width: 881px) {
  selector { position: absolute !important; right: 0; bottom: 0; height: 100%; width: auto !important; max-width: 62%; margin: 0 !important; z-index: 0; }
  selector .elementor-widget-container { height: 100%; }
  selector img { height: 100% !important; width: auto !important; max-width: 100%; object-fit: contain; object-position: right bottom; display: block; }
}
@media (min-width: 881px) and (max-width: 1440px) { selector { height: 90%; } }
@media (min-width: 881px) and (max-width: 1200px) { selector { height: 83%; } }
@media (min-width: 881px) and (max-width: 1024px) { selector { height: 75%; } }"""
mcp.rest('POST', f'wp/v2/pages/{PAGE}', {'meta': {'_elementor_data': json.dumps(data)}})
back = json.loads(mcp.rest('GET', f'wp/v2/pages/{PAGE}?context=edit&_fields=meta')['meta']['_elementor_data'])
assert back == data
print('saved')
