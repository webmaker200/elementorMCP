"""Create (or update) the password-protected "Publish Blog" page with an Elementor Pro form for blog post requests.

Submissions: saved in Elementor > Submissions and emailed to the site's admin address (email_to left at the Elementor
default, so no address is hard-coded here). The page is noindex. Category options are the live blog categories.
usage: python3 create_page.py --password PW      (first run creates the page; later runs update it, id in ../POST_ID.txt)
"""
import copy, json, os, random, string, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'healus', 'tools'))
import mcp  # noqa: E402

ROOT = os.path.join(HERE, '..')
ID_FILE = os.path.join(ROOT, 'POST_ID.txt')
SRC = '/tmp/claude-0/src_386954.json'      # California page: its lead form gives the site's form styling
random.seed(2611)


def nid():
    return ''.join(random.choice('0123456789abcdef') for _ in range(7))


def field(fid, label, ftype='text', width='100', required=False, placeholder='', **extra):
    f = {'_id': nid(), 'custom_id': fid, 'field_type': ftype, 'field_label': label, 'width': width,
         'required': 'true' if required else '', 'placeholder': placeholder}
    f.update(extra)
    return f


def build(categories):
    cats = 'Select a category|\n' + '\n'.join(c['name'] for c in categories if c['slug'] != 'uncategorized')   # empty value: required check fails until one is picked
    fields = [
        field('post_title', 'Post Title', required=True, placeholder='e.g. 10 Ways to Reduce Claim Denials'),
        field('post_slug', 'Post Slug (URL)', width='50', placeholder='e.g. reduce-claim-denials'),
        field('category', 'Post Category', 'select', '50', True, field_options=cats),
        field('tags', 'Tags', width='50', placeholder='Comma separated, e.g. denials, RCM'),
        field('focus_keyword', 'Focus Keyword', width='50', placeholder='Main SEO keyword'),
        field('meta_title', 'Meta Title', required=True, placeholder='Up to 60 characters'),
        field('meta_description', 'Meta Description', 'textarea', required=True, rows='3', placeholder='150–160 characters'),
        field('content_link', 'Content Sheet / Google Doc Link', 'url', required=True, placeholder='https://docs.google.com/document/d/...'),
        field('featured_image', 'Featured Image', 'upload', '50', file_sizes='2', file_types='jpg,jpeg,png,webp', allow_multiple_upload='', max_files=''),
        field('image_alt', 'Featured Image Alt Text', width='50', placeholder='Describe the image'),
        field('author', 'Author', width='50', placeholder='Name shown on the post'),
        field('publish_option', 'Publish Option', 'select', '50', True, field_options='Publish immediately\nSchedule for a date\nSave as draft for review'),
        field('publish_date', 'Publish Date (if scheduled)', 'date', '50', use_native_date='yes'),
        field('publish_time', 'Publish Time (if scheduled)', 'time', '50', use_native_time='yes'),
        field('internal_links', 'Internal Links to Add', 'textarea', rows='2', placeholder='Pages on our site to link from this post (one per line)'),
        field('notes', 'Notes for the Editor', 'textarea', rows='3', placeholder='Anything else we should know'),
        field('submitted_by', 'Submitted By', width='50', required=True, placeholder='Your name'),
        field('submitter_email', 'Your Email', 'email', '50', placeholder='For questions about this post'),
    ]
    ca = json.load(open(SRC))

    def walk(e):
        yield e
        for c in e.get('elements', []):
            yield from walk(c)
    tpl = next(e for top in ca for e in walk(top) if e.get('widgetType') == 'form')
    s = copy.deepcopy(tpl['settings'])
    for k in [k for k in s if k.startswith(('email_to', 'email_reply_to', 'email_subject', 'email_from', '__dynamic__', 'redirect', '_padding'))]:
        del s[k]
    s.update({
        'form_name': 'Publish Blog Request', 'form_fields': fields, 'button_text': 'Submit Blog for Publishing', 'button_width': '100',
        'submit_actions': ['save-to-database', 'email'],
        'email_subject': 'New Blog Publish Request: [field id="post_title"]', 'email_content': '[all-fields]',
        'email_from_name': 'MedCare MSO Blog Form', 'email_content_type': 'html',
        'success_message': 'Thanks! Your blog request has been submitted. We will publish it as requested.',
        'column_gap': {'unit': 'px', 'size': 24, 'sizes': []}, 'row_gap': {'unit': 'px', 'size': 22, 'sizes': []},
    })
    form = {'id': nid(), 'elType': 'widget', 'widgetType': 'form', 'isInner': False, 'elements': [], 'settings': s}
    heading = {'id': nid(), 'elType': 'widget', 'widgetType': 'heading', 'isInner': False, 'elements': [],
               'settings': {'title': 'Publish a Blog Post', 'header_size': 'h1', 'align': 'center', 'title_color': '#13314F',
                            'typography_typography': 'custom', 'typography_font_size': {'unit': 'rem', 'size': 2.4, 'sizes': []},
                            'typography_font_weight': '500'}}
    intro = {'id': nid(), 'elType': 'widget', 'widgetType': 'text-editor', 'isInner': False, 'elements': [],
             'settings': {'editor': '<p style="text-align:center">Fill in the details below and share the content as a Google Doc link '
                                    '(make sure it is shared with view access). Fields marked * are required.</p>',
                          'text_color': '#54595F'}}
    card = {'id': nid(), 'elType': 'container', 'isInner': True, 'elements': [form],
            'settings': {'content_width': 'full', 'background_background': 'classic', 'background_color': '#FFFFFF',
                         'padding': {'unit': 'px', 'top': '40', 'right': '44', 'bottom': '44', 'left': '44', 'isLinked': False},
                         'padding_mobile': {'unit': 'px', 'top': '26', 'right': '20', 'bottom': '28', 'left': '20', 'isLinked': False},
                         'border_border': 'solid', 'border_width': {'unit': 'px', 'top': '1', 'right': '1', 'bottom': '1', 'left': '1', 'isLinked': True},
                         'border_color': '#E8EFF4', 'border_radius': {'unit': 'px', 'top': '20', 'right': '20', 'bottom': '20', 'left': '20', 'isLinked': True},
                         'box_shadow_box_shadow_type': 'yes',
                         'box_shadow_box_shadow': {'horizontal': 0, 'vertical': 14, 'blur': 36, 'spread': 0, 'color': 'rgba(19, 49, 79, 0.08)'}}}
    page = {'id': nid(), 'elType': 'container', 'isInner': False, 'elements': [heading, intro, card],
            'settings': {'content_width': 'boxed', 'boxed_width': {'unit': 'px', 'size': 920, 'sizes': []}, 'flex_gap': {'unit': 'px', 'size': 18, 'column': '18', 'row': '18'},
                         'background_background': 'classic', 'background_color': '#F8F8F8',
                         'padding': {'unit': 'px', 'top': '70', 'right': '20', 'bottom': '90', 'left': '20', 'isLinked': False},
                         'padding_mobile': {'unit': 'px', 'top': '40', 'right': '16', 'bottom': '60', 'left': '16', 'isLinked': False}}}
    return [page]


def main():
    pw = sys.argv[sys.argv.index('--password') + 1]
    cats = mcp.rest('GET', 'wp/v2/categories?per_page=100&_fields=id,name,slug')
    data = build(cats)
    body = {'title': 'Publish Blog', 'slug': 'publish-blog', 'status': 'publish', 'password': pw, 'template': 'elementor_header_footer',
            'meta': {'_elementor_data': json.dumps(data, ensure_ascii=False), '_elementor_edit_mode': 'builder',
                     '_elementor_template_type': 'wp-page', '_yoast_wpseo_meta-robots-noindex': '1', '_yoast_wpseo_meta-robots-nofollow': '1'}}
    url = 'wp/v2/pages?_fields=id,status,link'
    if os.path.exists(ID_FILE):
        url = f'wp/v2/pages/{open(ID_FILE).read().strip()}?_fields=id,status,link'
    tmp = '/tmp/claude-0/_pb_body.json'
    json.dump(body, open(tmp, 'w'), ensure_ascii=False)
    res = subprocess.run(['curl', '-sS', '-m', '120', '-X', 'POST', '-H', mcp.AUTH, '-H', 'Content-Type: application/json; charset=utf-8',
                          '--data-binary', '@' + tmp, mcp.API + url], capture_output=True, text=True)
    os.remove(tmp)
    r = json.loads(res.stdout)
    assert 'id' in r, res.stdout[:500]
    os.makedirs(ROOT, exist_ok=True)
    open(ID_FILE, 'w').write(str(r['id']))
    print('page', r['id'], r['status'], r['link'])


if __name__ == '__main__':
    main()
