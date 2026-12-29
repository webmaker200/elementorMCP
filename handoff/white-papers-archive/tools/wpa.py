"""White papers library archive, from "white-papers-library.html". Three Elementor templates:
  card     loop item  one white paper in the grid
  banner   loop item  the newest white paper ("Featured · Newest")
  archive  the archive: hero, banner grid (1 newest post), library grid (all papers), demo band
All per-paper content is dynamic (title, link, date, featured image, ACF thumbnail_image / thumbnail_text, and the custom
fields in fields.py). Things V4 local styles can't hold (masks, gradient text, line clamp, :empty) and the filter /
"Show all" script are in HELPER, an HTML widget at the end of the archive; it finds elements by their data-wpl attribute."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'white-paper-human-oversight', 'tools'))
import whp  # noqa: E402
from whp import F, INK, SLATE, MUTE, BLUE, WASH, FOCUS, ARROW, DOWN, icon, t  # noqa: E402

MEDIA = json.load(open(os.path.join(HERE, '..', 'media.json')))
SITE = 'https://medcaredemo.online/medcare/'
DEMO_URL = 'https://medcaremso.com/request-demo/'
BAND = 'background-image: radial-gradient(130% 160% at 0% 0%, #0B6AA6 0%, #023B5C 52%, #14212B 100%); '
EASE = '0.25s cubic-bezier(0.2,0,0,1)'
BPS = ('laptop', 'tablet_extra', 'tablet', 'mobile_extra', 'mobile')


def at(bps, css):
    return ''.join(f' @media(--{b}){{{css}}}' for b in bps)


def tag(name, **s):
    return {'name': name, 'settings': s}


def field(key):
    return tag('post-custom-field', custom_key=key)


TITLE, URL = tag('post-title'), tag('post-url')
THUMB = tag('acf-image', key='field_6718ce1480939:thumbnail_image')
TEXT = tag('acf-text', key='field_6718e50329e67:thumbnail_text')
EXCERPT = tag('post-excerpt', max_length=160)
MONTH = tag('post-date', type='post_date_gmt', format='custom', custom_format='M Y')
FEATURED = tag('post-featured-image')


def el(kind, cid, kids='', cfg=None, css='', cls=None, wpl=None, attrs=()):
    cfg = dict(cfg or {})
    a = ([('data-wpl', wpl)] if wpl else []) + list(attrs)
    if a:
        cfg['attributes'] = [{'key': k, 'value': v} for k, v in a]
    return whp.b.el(kind, cid, kids, cfg=cfg or None, css=css, cls=cls)


def box(cid, kids='', css='', link=None, anchor=None, tagname=None, **k):
    cfg = {}
    if link:
        cfg['link'] = {'destination': link}
    if anchor:
        cfg['_cssid'] = anchor
    if tagname:
        cfg['tag'] = tagname
    return el('e-div-block', cid, kids, cfg, 'padding: 0px; min-width: 0px; ' + css, **k)


def p(cid, text, css, **k):
    return el('e-paragraph', cid, '', {'paragraph': text}, css, **k)


def h(cid, tagname, text, css, **k):
    return el('e-heading', cid, '', {'tag': tagname, 'title': text}, css, **k)


def image(cid, src, css, **k):
    return el('e-image', cid, '', {'image': {'src': src, 'size': k.pop('size', 'full')}}, css, **k)


COVER = 'position: absolute; top: 0px; left: 0px; width: 100%; height: 100%; max-width: none; object-fit: cover; '
GLASS = 'background-color: rgba(255,255,255,0.82); backdrop-filter: blur(20px) saturate(180%); '


def ring(path, color, size, glyph=16):
    return (f'&::after{{content: ""; flex-shrink: 0; width: {size}px; height: {size}px; box-sizing: border-box; border: 2px solid {color}; border-radius: 999px; '
            f'background-image: {icon(path, color)}; background-position: center center; background-repeat: no-repeat; background-size: {glyph}px {glyph}px;}} ')


def pill(cid, label, link, color, path=ARROW, height=56, css='', hover='rgba(255,255,255,0.65)', bg='rgba(255,255,255,0.3)'):
    r = height - 16 if height == 56 else height - 12
    return box(cid, p(cid + '-t', label, t(15, 1, color, 500, None, 'white-space: nowrap;')), (
        f'display: inline-flex; flex-direction: row; align-items: center; justify-content: space-between; gap: 12px; height: {height}px; padding: 0px 6px 0px {26 if height == 56 else 22}px; '
        f'width: max-content; max-width: 100%; box-sizing: border-box; border: 2px solid {color}; border-radius: 999px; background-color: {bg}; backdrop-filter: blur(16px) saturate(180%); '
        f'text-decoration: none; transition: background-color {EASE}; {FOCUS} &:hover{{background-color: {hover};}} ' + ring(path, color, r) + css), link=link)


EYE = t(12, 1.4, BLUE, 500, '0.12em', 'text-transform: uppercase;')
CHIP = 'display: inline-flex; align-items: center; border-radius: 999px; white-space: nowrap; width: max-content; '


# ---- loop items ----------------------------------------------------------------------------------------------------------
def card():
    chip = CHIP + 'height: 26px; padding: 0px 11px; box-sizing: border-box; '
    media = box('media',
                image('thumb', THUMB, COVER, wpl='thumb') + image('thumb-f', FEATURED, COVER, wpl='thumb-fallback')
                + box('chips', p('cat', field('white_paper_category'), chip + GLASS + t(11.5, 1.2, BLUE, 500), wpl='cat')
                      + p('new', 'New', chip + f'border: 2px solid {BLUE}; background-color: rgba(255,255,255,0.7); backdrop-filter: blur(16px); margin-left: auto; ' + t(11.5, 1.2, BLUE, 500).replace('margin: 0px; ', ''), wpl='new'),
                      'position: absolute; z-index: 2; left: 10px; right: 10px; top: 10px; display: flex; flex-direction: row; justify-content: space-between; gap: 8px; width: auto;')
                + box('tile', p('num', field('white_paper_stat'), t(26, 1.05, BLUE, 300, '-0.045em'), wpl='num') + p('num-l', field('white_paper_stat_label'), t(11.5, 1.3, SLATE), wpl='num-label')
                      + p('date', MONTH, t(26, 1.05, BLUE, 300, '-0.045em'), wpl='date') + p('date-l', 'Published', t(11.5, 1.3, SLATE), wpl='date-label'),
                      'position: absolute; z-index: 2; left: 10px; bottom: 10px; width: max-content; max-width: calc(100% - 20px); display: flex; flex-direction: column; gap: 2px; '
                      'padding: 10px 14px; border-radius: 12px; box-shadow: 0px 16px 30px -18px rgba(2,40,66,0.5); ' + GLASS),
                'position: relative; width: 100%; height: 168px; flex-shrink: 0; border-radius: 12px; overflow: hidden; background-color: #EAF5FF; '
                '&::after{content: ""; position: absolute; top: 0px; left: 0px; right: 0px; bottom: 0px; z-index: 1; background-image: linear-gradient(0deg, rgba(2,30,48,0.5), rgba(2,30,48,0) 60%);}')
    body = box('body', p('no', 'White paper', t(11, 1.5, MUTE, 500, '0.12em', 'text-transform: uppercase;'), wpl='no')
               + h('title', 'h3', TITLE, t('16.5px', 1.35, INK, 500, '-0.015em') + at(BPS, 'font-size: 16.5px; line-height: 1.35;'))
               + p('text', TEXT, t(13.5, 1.55, SLATE), wpl='text') + p('excerpt', EXCERPT, t(13.5, 1.55, SLATE), wpl='text-fallback'),
               'display: flex; flex-direction: column; gap: 8px; width: 100%; padding: 16px 8px 14px; flex-grow: 1;')
    foot = box('foot', p('read', 'Read paper', t(13.5, 1.3, BLUE, 500)),
               'display: flex; flex-direction: row; align-items: center; justify-content: space-between; width: 100%; padding: 10px 8px 4px; border-top: 1px solid rgba(3,103,161,0.08); ' + ring(ARROW, BLUE, 32, 14))
    return box('card', media + body + foot, (
        'display: flex; flex-direction: column; align-items: stretch; gap: 0px; position: relative; overflow: hidden; width: 100%; height: 100%; box-sizing: border-box; padding: 10px; border-radius: 16px; text-decoration: none; '
        'background-color: rgba(255,255,255,0.72); box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.08), 0px 24px 60px -32px rgba(2,40,66,0.25); '
        f'transition: transform {EASE}, box-shadow {EASE}; {FOCUS} '
        '&:hover{transform: translateY(-4px); box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.16), 0px 36px 70px -30px rgba(2,40,66,0.35);}'), link=URL, wpl='card')


def banner():
    chip = CHIP + 'height: 28px; padding: 0px 12px; gap: 8px; background-color: rgba(255,255,255,0.12); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.25); '
    white = lambda size, lh, w=400, ls=None, x='': t(size, lh, '#FFFFFF', w, ls, x)
    left = box('b-l',
               box('b-chips', p('b-cat', field('white_paper_category'), chip + white(12, 1.2, 500) + '&::before{content: ""; width: 7px; height: 7px; border-radius: 50%; background-color: #9CD8F6;}', wpl='b-cat')
                   + p('b-date', MONTH, chip + white(12, 1.2, 500)), 'display: flex; flex-direction: row; flex-wrap: wrap; gap: 8px; width: 100%;')
               + h('b-title', 'h2', TITLE, white('clamp(24px,2.6vw,34px)', 1.15, 300, '-0.035em') + at(BPS, 'font-size: clamp(24px,2.6vw,34px); line-height: 1.15;'))
               + p('b-text', TEXT, white(15, 1.65, 400, None, 'max-width: 500px;') + 'opacity: 0.88;', wpl='text') + p('b-excerpt', EXCERPT, white(15, 1.65, 400, None, 'max-width: 500px;') + 'opacity: 0.88;', wpl='text-fallback')
               + box('b-btn', p('b-btn-t', 'Read the paper', white(15, 1, 500, None, 'white-space: nowrap;')),
                     'display: inline-flex; flex-direction: row; align-items: center; gap: 12px; height: 48px; padding: 0px 5px 0px 22px; margin-top: 4px; width: max-content; box-sizing: border-box; '
                     'border: 2px solid #FFFFFF; border-radius: 999px; background-color: rgba(255,255,255,0.1); ' + ring(ARROW, '#FFFFFF', 36)),
               'position: relative; z-index: 1; width: 50%; display: flex; flex-direction: column; align-items: flex-start; justify-content: center; gap: 16px; box-sizing: border-box; padding: clamp(24px,3.4vw,40px); '
               + at(('tablet', 'mobile_extra', 'mobile'), 'width: 100%;'))
    num, lab = t('clamp(22px,2.2vw,30px)', 1.05, BLUE, 300, '-0.045em'), t(12, 1.35, SLATE)
    tile = ('display: flex; flex-direction: column; gap: 4px; width: 33.333%; box-sizing: border-box; padding: 14px 16px; border-radius: 16px; box-shadow: 0px 20px 40px -24px rgba(2,40,66,0.5); ' + GLASS
            + '@media(--mobile){padding: 10px;}')
    stats = ''.join(box(f'bs{i}', p(f'bs{i}n', field(f'white_paper_stat{s}'), num, wpl='num') + p(f'bs{i}l', field(f'white_paper_stat{s}_label'), lab, wpl='num-label'), tile, wpl='stat')
                    for i, s in enumerate(('', '_2', '_3')))
    right = box('b-r', image('b-img', FEATURED, COVER + 'object-position: 60% 30%; ')
                + p('b-new', 'New white paper', CHIP + 'position: absolute; z-index: 2; left: 14px; top: 14px; height: 30px; padding: 0px 14px; background-color: rgba(2,59,92,0.45); backdrop-filter: blur(20px) saturate(180%); '
                    'box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.45); ' + white(12, 1.2, 500))
                + box('b-stats', stats, 'position: absolute; z-index: 2; left: 14px; right: 14px; bottom: 14px; width: auto; display: flex; flex-direction: row; align-items: stretch; gap: 8px;'),
                'position: relative; width: calc(50% - 20px); min-height: 340px; margin: 10px; border-radius: 16px; overflow: hidden; '
                '&::after{content: ""; position: absolute; top: 0px; left: 0px; right: 0px; bottom: 0px; z-index: 1; background-image: linear-gradient(0deg, rgba(2,30,48,0.55), rgba(2,30,48,0) 55%);}'
                + at(('tablet', 'mobile_extra', 'mobile'), 'width: calc(100% - 20px);'))
    return box('banner', left + right, (
        'display: flex; flex-direction: row; justify-content: space-between; align-items: stretch; position: relative; overflow: hidden; width: 100%; border-radius: 24px; text-decoration: none; '
        + BAND + f'box-shadow: 0px 40px 90px -40px rgba(2,40,66,0.5); transition: transform {EASE}; {FOCUS} &:hover{{transform: translateY(-2px);}}'
        + at(('tablet', 'mobile_extra', 'mobile'), 'flex-direction: column;')), link=URL, wpl='banner')


# ---- archive -------------------------------------------------------------------------------------------------------------
def section(cid, kids, css, anchor=None):
    cfg = {'tag': 'section'}
    if anchor:
        cfg['_cssid'] = anchor
    return el('e-flexbox', cid, kids, cfg, 'display: flex; flex-direction: column; align-items: stretch; width: 100%; position: relative; ' + css, cls=['parent-container'])


def callback():
    row = lambda cid, a, v, url: box(cid, p(cid + 'a', a, t(15, 1.5, '#FFFFFF') + 'opacity: 0.75;') + p(cid + 'b', v, t(15, 1.5, '#FFFFFF')), (
        f'display: flex; flex-direction: row; justify-content: space-between; gap: 12px; width: 100%; padding: 14px 0px; border-top: 1px solid rgba(255,255,255,0.2); text-decoration: none; {FOCUS}'), link=url)
    return section('s-call', box('call', box('call-l', p('call-e', 'Your growth, our promise', t(12, 1.4, '#9CD8F6', 500, '0.12em', 'text-transform: uppercase;'))
                                             + h('call-t', 'h2', 'Schedule a free demo', t('clamp(32px,4vw,52px)', 1.08, '#FFFFFF', 300, '-0.045em') + at(BPS, 'font-size: clamp(32px,4vw,52px); line-height: 1.08;'))
                                             + p('call-p', 'A member of our team will get in touch with you in 12 hours. If you’d like to talk to someone now, give us a call at <span>800-640-6409</span>.', t(16, 1.7, '#FFFFFF', 400, None, 'max-width: 520px;') + 'opacity: 0.92;'),
                                             'display: flex; flex-direction: column; gap: 20px; width: 48%; ' + at(('tablet', 'mobile_extra', 'mobile'), 'width: 100%;'))
                                 + box('call-r', p('call-k', 'Talk to a billing expert', t(12, 1.4, '#9CD8F6', 500, '0.12em', 'text-transform: uppercase;'))
                                       + pill('call-b', 'Request demo', DEMO_URL, '#FFFFFF', css='width: 100%; margin: 18px 0px;', hover='rgba(255,255,255,0.2)', bg='rgba(255,255,255,0.1)')
                                       + row('r1', 'Phone', '800-640-6409', 'tel:+18006406409') + row('r2', 'Email', 'info@medcaremso.com', 'mailto:info@medcaremso.com'),
                                       'display: flex; flex-direction: column; gap: 0px; width: 46%; box-sizing: border-box; padding: 28px 28px 14px; border-radius: 16px; background-color: rgba(255,255,255,0.1); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.25); '
                                       + at(('tablet', 'mobile_extra', 'mobile'), 'width: 100%;') + '@media(--mobile){padding: 20px 20px 8px;}'),
                                 'display: flex; flex-direction: row; justify-content: space-between; align-items: center; gap: 48px; width: 100%; box-sizing: border-box; padding: clamp(28px,5vw,64px); border-radius: 24px; '
                                 + BAND + 'box-shadow: 0px 40px 90px -40px rgba(2,40,66,0.5); ' + at(('tablet', 'mobile_extra', 'mobile'), 'flex-direction: column; align-items: stretch; gap: 32px;')),
                   'padding-top: 56px; padding-bottom: 80px;', anchor='callback')


def archive():
    h1 = 'clamp(56px,8vw,112px)'
    crumbs = box('crumb', p('c1', 'Resources', t(13, 1.5, MUTE)) + p('c2', '/', t(13, 1.5, MUTE)) + p('c3', 'White papers', t(13, 1.5, INK)),
                 'display: flex; flex-direction: row; gap: 10px; width: 100%;', tagname='nav', attrs=[('aria-label', 'Breadcrumb')])
    copy = box('hero-c', crumbs
               + h('h1', 'h1', 'White <span>papers</span>', t(h1, 0.98, INK, 300, '-0.055em') + at(BPS, f'font-size: {h1}; line-height: 0.98;'), cls=['heading-main'], wpl='h1')
               + box('hero-p', p('lead', 'Strategic insights, perspectives, and industry trends', t('clamp(20px,2vw,24px)', 1.35, INK, 400, '-0.02em'))
                     + p('intro', 'Research-based analysis of medical billing and the healthcare landscape, written for the providers who run it. Find the problem your practice is facing, and how to solve it.', t(17, 1.7, SLATE)),
                     'display: flex; flex-direction: column; gap: 12px; width: 100%; max-width: 480px;')
               + box('hero-b', pill('cta1', 'Browse white papers', '#library', BLUE, DOWN) + pill('cta2', 'Request a consultation', DEMO_URL, BLUE),
                     'display: flex; flex-direction: row; flex-wrap: wrap; gap: 14px; width: 100%;'),
               'position: relative; z-index: 1; display: flex; flex-direction: column; align-items: flex-start; gap: 26px; width: 100%; max-width: 580px; '
               + at(('mobile_extra', 'mobile'), 'max-width: 100%;'))
    photo = image('hero-i', {'id': MEDIA['hero']['id'], 'alt': ''},
                  'position: absolute; z-index: 0; top: 0px; right: 0px; width: 62%; height: 100%; max-width: none; object-fit: cover; object-position: 50% 18%; '
                  + at(('tablet', 'mobile_extra', 'mobile'), 'width: 100%; height: 440px; right: 0px;'), wpl='hero-photo')
    hero = section('s-hero', photo + copy, 'justify-content: center; min-height: clamp(600px,52vw,720px); padding-top: 56px; padding-bottom: 72px; overflow: hidden; '
                   + at(('tablet', 'mobile_extra', 'mobile'), 'min-height: 0px; padding-top: 360px; padding-bottom: 24px;'))
    featured = section('s-feat', p('feat-e', 'Featured · Newest', 'display: flex; flex-direction: row; align-items: center; gap: 16px; white-space: nowrap; width: 100%; ' + EYE
                                   + '&::after{content: ""; flex-grow: 1; height: 1px; background-color: rgba(3,103,161,0.12);}') + box('slot-banner', '', 'width: 100%;'),
                       'gap: 24px; padding-top: 40px; padding-bottom: 56px;')
    head = box('lib-h', box('lib-l', p('lib-e', 'All white papers', EYE)
                            + h('lib-t', 'h2', 'The research, <span>in plain sight</span>', t('clamp(32px,3.8vw,48px)', 1.12, INK, 300, '-0.04em') + at(BPS, 'font-size: clamp(32px,3.8vw,48px); line-height: 1.12;'), cls=['specialties-heading'], wpl='h2'),
                            'display: flex; flex-direction: column; gap: 14px; width: 48%; ' + at(('tablet', 'mobile_extra', 'mobile'), 'width: 100%;'))
               + p('lib-p', 'Authoritative, research-based analysis of billing, coding, compliance, and AI in the revenue cycle. If a paper raises questions for your practice, request a callback and a billing specialist will get back to you.',
                   t(16, 1.7, SLATE) + 'width: 47%; ' + at(('tablet', 'mobile_extra', 'mobile'), 'width: 100%;')),
               'display: flex; flex-direction: row; justify-content: space-between; align-items: flex-end; gap: 24px; width: 100%; ' + at(('tablet', 'mobile_extra', 'mobile'), 'flex-direction: column; align-items: flex-start;'))
    library = section('s-lib', head + box('slot-grid', '', 'width: 100%; display: flex; flex-direction: column; gap: 24px;', wpl='slot-grid'), 'gap: 24px; padding-top: 56px; padding-bottom: 56px;', anchor='library')
    return el('e-flexbox', 'page', hero + featured + library + callback(), {}, (
        f'display: flex; flex-direction: column; align-items: stretch; gap: 0px; width: 100%; padding: 0px; background-color: {WASH}; '
        'background-image: radial-gradient(60% 900px at 85% 0px, rgba(156,216,246,0.18), transparent 70%), radial-gradient(50% 900px at 0% 0px, rgba(156,216,246,0.28), transparent 70%);'), wpl='page')


def payload(which, pid, dry=False):
    whp.b = whp.B()
    xml = {'card': card, 'banner': banner, 'archive': archive}[which]()
    b = whp.b
    return {'post_id': pid, 'xml_structure': xml, 'element_config': b.cfg, 'style': b.style, 'classes': b.classes, 'mode': 'replace_children', 'dry_run': dry}


def loop_grid(eid, template, posts, cols, offset=0):
    """Elementor Pro Loop Grid widget; newest first. Edit the card / banner design in its loop template."""
    s = {'template_id': str(template), 'post_query_post_type': 'whitepaper', 'post_query_orderby': 'post_date', 'post_query_order': 'desc',
         'columns': cols, 'columns_tablet': min(cols, 2), 'columns_mobile': 1, 'posts_per_page': posts, 'equal_height': 'yes',
         'column_gap': {'unit': 'px', 'size': 20, 'sizes': []}, 'row_gap': {'unit': 'px', 'size': 20, 'sizes': []},
         'nothing_found_message_text': 'New white papers are on the way.'}
    if offset:
        s['post_query_offset'] = offset
    return {'id': eid, 'elType': 'widget', 'widgetType': 'loop-grid', 'settings': s, 'elements': []}


HELPER = open(os.path.join(HERE, 'helper.html')).read()
