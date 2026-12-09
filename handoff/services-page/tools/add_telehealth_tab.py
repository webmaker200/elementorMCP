"""Add "Telehealth Billing Services" as the last tab on the Services page (3943) and replace the hover script.

- tab 13: copy of the last tab's content (heading, text, Learn More button, image) with new ids;
  Learn More links to the Telehealth billing services page (411943); image = tab-telehealth-billing.webp
- hover script: one generic handler for every title in .services-nav-tabs (uses each title's aria-controls),
  so new tabs work without editing the script.
usage: python3 add_telehealth_tab.py IMAGE_ID IMAGE_URL
"""
import copy, json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402

PAGE, TELE_PAGE = 3943, 411943
IMG_ID, IMG_URL = int(sys.argv[1]), sys.argv[2]
TITLE = 'Telehealth Billing Services'
TEXT = ('<p>MedCare MSO’s telehealth billing services cover every virtual visit, from eligibility checks to final payment. '
        'Our coders apply the right place-of-service codes and modifiers for each payer, track telehealth payment rules '
        'and follow up on underpaid video and audio-only claims.</p>')
SCRIPT = """<script>
document.addEventListener("DOMContentLoaded", function () {
  /* Services page: hovering a service name shows its panel on the right. Works for any number of tabs. */
  document.querySelectorAll(".services-nav-tabs").forEach(function (widget) {
    var titles = widget.querySelectorAll(".e-n-tabs-heading .e-n-tab-title");
    function activate(title) {
      titles.forEach(function (t) {
        var on = t === title;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.setAttribute("tabindex", on ? "0" : "-1");
        var panel = document.getElementById(t.getAttribute("aria-controls"));
        if (panel) { panel.classList.toggle("e-active", on); }
      });
    }
    titles.forEach(function (t) {
      t.addEventListener("mouseover", function () { activate(t); });
      t.addEventListener("focus", function () { activate(t); });
    });
  });
});
</script>"""

r = mcp.rest('GET', f'wp/v2/pages/{PAGE}?context=edit&_fields=meta')
data = json.loads(r['meta']['_elementor_data'])
os.makedirs(os.path.join(HERE, '..', 'backup'), exist_ok=True)
json.dump(data, open(os.path.join(HERE, '..', 'backup', f'services_{PAGE}_{time.strftime("%Y%m%d-%H%M%S")}.json'), 'w'))

seen = set()
def walk(e):
    seen.add(e['id'])
    for c in e.get('elements', []):
        walk(c)
for e in data:
    walk(e)
def nid():
    while True:
        i = '%07x' % random.randrange(16 ** 7)
        if i not in seen:
            seen.add(i)
            return i

sec = data[1]
tabs = next(e for e in sec['elements'] if e.get('widgetType') == 'nested-tabs')
html = next(e for e in sec['elements'] if e.get('widgetType') == 'html')
if any(t['tab_title'] == TITLE for t in tabs['settings']['tabs']):
    sys.exit('Telehealth tab already present')

tabs['settings']['tabs'].append({'tab_title': TITLE, 'element_id': 'service-page-tab13', '_id': nid()})
new = copy.deepcopy(tabs['elements'][-1])
def reid(e):
    e['id'] = nid()
    for c in e.get('elements', []):
        reid(c)
reid(new)
new['settings']['_title'] = 'Tab #13'
for w in new['elements'][0]['elements']:
    s = w['settings']
    if w['widgetType'] == 'heading':
        s['title'] = TITLE
    elif w['widgetType'] == 'text-editor':
        s['editor'] = TEXT
    elif w['widgetType'] == 'button':
        s['__dynamic__']['link'] = s['__dynamic__']['link'].replace('390651', str(TELE_PAGE))
    elif w['widgetType'] == 'image':
        s['image'] = {'id': IMG_ID, 'url': IMG_URL, 'alt': 'Telehealth billing services illustration', 'source': 'library', 'size': ''}
tabs['elements'].append(new)
html['settings']['html'] = SCRIPT

mcp.rest('POST', f'wp/v2/pages/{PAGE}', {'meta': {'_elementor_data': json.dumps(data)}})
back = json.loads(mcp.rest('GET', f'wp/v2/pages/{PAGE}?context=edit&_fields=meta')['meta']['_elementor_data'])
assert back == data, 'stored data differs'
print('tabs', len(tabs['settings']['tabs']), 'content', len(tabs['elements']))
