"""Case studies archive, from "Case Study Design Brief - Case Studies". Four Elementor templates:
  hero     loop item  the glass card floating on the banner photo (one chosen case study)
  banner   loop item  the newest case study ("Featured · Newest")
  card     loop item  one case study in the grid
  archive  the archive: banner, featured grid (1 newest post), library grid (all posts), demo band
All per-study content is dynamic: title, link, date, featured image, ACF thumbnail_image / thumbnail_text and the case_study_*
custom fields (fields.py). Shares its building blocks with ../../white-papers-archive. Things V4 local styles can't hold and
the filter / "Show all" script are in helper.html, which finds elements by their data-csl attribute."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'white-papers-archive', 'tools'))
import wpa  # noqa: E402
from wpa import (whp, F, INK, SLATE, MUTE, BLUE, WASH, FOCUS, ARROW, DOWN, t, at, tag, field, el, box, p, h, image, ring, pill, section,  # noqa: E402,F401
                 callback, BPS, BAND, EASE, COVER, GLASS, EYE, CHIP, TITLE, URL, THUMB, TEXT, FEATURED, DEMO_URL)

MEDIA = json.load(open(os.path.join(HERE, '..', 'media.json')))
GREEN = '#5E8A2C'
NARROW, PHONES = ('tablet', 'mobile_extra', 'mobile'), ('mobile_extra', 'mobile')
DAY = tag('post-date', type='post_date_gmt', format='custom', custom_format='j M Y')


def f(key):
    return field('case_study_' + key)


def was(cid, size):
    """Old value, struck through. Hidden when the field is empty."""
    return p(cid, f('from'), t(size, 1.2, MUTE, 300) + 'text-decoration: line-through; text-decoration-color: rgba(107,122,135,0.5); ', wpl='from')


# ---- loop items ----------------------------------------------------------------------------------------------------------
def hero():
    return box('hc', p('hc-c', f('client'), t(11, 1.4, BLUE, 500, '0.12em', 'text-transform: uppercase;'), wpl='client')
               + box('hc-v', was('hc-f', 16) + p('hc-n', f('stat'), t(36, 1.1, GREEN, 200, '-0.045em'), wpl='num'),
                     'display: flex; flex-direction: row; align-items: baseline; gap: 8px; width: 100%;')
               + p('hc-l', f('stat_label'), t(13, 1.4, INK), wpl='num-label'), (
        'display: flex; flex-direction: column; gap: 6px; width: 240px; max-width: 100%; box-sizing: border-box; padding: 20px 22px; border-radius: 16px; text-decoration: none; '
        'background-color: rgba(255,255,255,0.55); backdrop-filter: blur(20px) saturate(180%); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.7), 0px 30px 70px -30px rgba(2,40,66,0.35); '
        f'transition: background-color {EASE}, box-shadow {EASE}; {FOCUS} '
        '&:hover{background-color: rgba(255,255,255,0.8); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.9), 0px 36px 80px -28px rgba(2,40,66,0.5);}'), link=URL, wpl='float')


def card():
    chip = CHIP + 'height: 26px; padding: 0px 11px; box-sizing: border-box; '
    media = box('media',
                image('thumb', THUMB, COVER + 'object-position: 50% 30%; ', wpl='thumb') + image('thumb-f', FEATURED, COVER + 'object-position: 60% 22%; ', wpl='thumb-fallback')
                + box('chips', p('tag', f('tag'), chip + GLASS + t(11.5, 1.2, BLUE, 500), wpl='tag')
                      + p('new', 'New', chip + f'border: 2px solid {BLUE}; background-color: rgba(255,255,255,0.7); backdrop-filter: blur(16px); ' + t(11.5, 1.2, BLUE, 500).replace('margin: 0px; ', '') + 'margin-left: auto; ', wpl='new'),
                      'position: absolute; z-index: 2; left: 10px; right: 10px; top: 10px; display: flex; flex-direction: row; justify-content: space-between; gap: 8px; width: auto;')
                + box('tile', box('tile-v', was('from', 13) + p('arr', '→', t(12, 1.2, MUTE), wpl='arrow', attrs=[('aria-hidden', 'true')]) + p('num', f('stat'), t(26, 1.05, GREEN, 300, '-0.045em'), wpl='num'),
                                  'display: flex; flex-direction: row; align-items: baseline; gap: 6px; width: 100%;')
                      + box('tile-l', p('num-l', f('stat_label'), t(11.5, 1.3, SLATE), wpl='num-label') + p('num-x', f('stat_note'), t(11.5, 1.3, SLATE), wpl='num-note'),
                            'display: flex; flex-direction: row; flex-wrap: wrap; gap: 0px; width: 100%;'),
                      'position: absolute; z-index: 2; left: 10px; bottom: 10px; width: max-content; max-width: calc(100% - 20px); display: flex; flex-direction: column; gap: 2px; '
                      'padding: 10px 14px; border-radius: 12px; box-shadow: 0px 16px 30px -18px rgba(2,40,66,0.5); ' + GLASS, wpl='tile'),
                'position: relative; width: 100%; height: 168px; flex-shrink: 0; border-radius: 12px; overflow: hidden; background-color: #EAF5FF; '
                '&::after{content: ""; position: absolute; top: 0px; left: 0px; right: 0px; bottom: 0px; z-index: 1; background-image: linear-gradient(0deg, rgba(2,30,48,0.5), rgba(2,30,48,0) 60%);}')
    eye = t(11, 1.5, MUTE, 500, '0.12em', 'text-transform: uppercase;')
    body = box('body', p('client', f('client'), eye, wpl='client') + p('client-f', 'Case study', eye, wpl='client-fallback')
               + h('title', 'h3', TITLE, t('16.5px', 1.35, INK, 500, '-0.015em') + at(BPS, 'font-size: 16.5px; line-height: 1.35;'))
               + p('text', TEXT, t(13.5, 1.55, SLATE), wpl='text') + p('text-f', f('summary'), t(13.5, 1.55, SLATE), wpl='text-fallback')
               + p('cat', f('category'), 'margin: 0px;', wpl='cat') + p('date', DAY, 'margin: 0px;', wpl='date'),
               'display: flex; flex-direction: column; gap: 8px; width: 100%; padding: 16px 8px 14px; flex-grow: 1;')
    foot = box('foot', p('read', 'Read more', t(13.5, 1.3, BLUE, 500)),
               'display: flex; flex-direction: row; align-items: center; justify-content: space-between; width: 100%; padding: 10px 8px 4px; border-top: 1px solid rgba(3,103,161,0.08); ' + ring(ARROW, BLUE, 32, 14), wpl='foot')
    return box('card', media + body + foot, (
        'display: flex; flex-direction: column; align-items: stretch; gap: 0px; position: relative; overflow: hidden; width: 100%; height: 100%; box-sizing: border-box; padding: 10px; border-radius: 16px; text-decoration: none; '
        'background-color: rgba(255,255,255,0.72); box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.08), 0px 24px 60px -32px rgba(2,40,66,0.25); '
        f'transition: transform {EASE}, box-shadow {EASE}; {FOCUS} '
        '&:hover{transform: translateY(-4px); box-shadow: 0px 0px 0px 1px rgba(3,103,161,0.16), 0px 36px 70px -30px rgba(2,40,66,0.35);}'), link=URL, wpl='card')


def banner():
    chip = CHIP + 'height: 28px; padding: 0px 12px; gap: 8px; background-color: rgba(255,255,255,0.12); box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.25); '
    white = lambda size, lh, w=400, ls=None, x='': t(size, lh, '#FFFFFF', w, ls, x)
    para = white(15, 1.65, 400, None, 'max-width: 500px;') + 'opacity: 0.88;'
    left = box('b-l',
               box('b-chips', p('b-cl', f('client'), chip + white(12, 1.2, 500) + '&::before{content: ""; position: relative; width: 7px; height: 7px; border-radius: 50%; background-color: #9CD8F6;}', wpl='chip')
                   + p('b-tag', f('tag'), chip + white(12, 1.2, 500), wpl='chip') + p('b-per', f('period'), chip + white(12, 1.2, 500), wpl='chip'),
                   'display: flex; flex-direction: row; flex-wrap: wrap; gap: 8px; width: 100%;')
               + h('b-title', 'h2', TITLE, white('clamp(24px,2.6vw,34px)', 1.15, 300, '-0.035em') + at(BPS, 'font-size: clamp(24px,2.6vw,34px); line-height: 1.15;'))
               + p('b-text', f('summary'), para, wpl='text') + p('b-text-f', TEXT, para, wpl='text-fallback')
               + box('b-btn', p('b-btn-t', 'Read more', white(15, 1, 500, None, 'white-space: nowrap;')),
                     'display: inline-flex; flex-direction: row; align-items: center; gap: 12px; height: 48px; padding: 0px 5px 0px 22px; margin-top: 4px; width: max-content; box-sizing: border-box; '
                     f'border: 2px solid #FFFFFF; border-radius: 999px; background-color: rgba(255,255,255,0.1); transition: background-color {EASE}; ' + ring(ARROW, '#FFFFFF', 36), wpl='b-btn'),
               'position: relative; z-index: 1; width: 50%; display: flex; flex-direction: column; align-items: flex-start; justify-content: center; gap: 16px; box-sizing: border-box; padding: clamp(24px,3.4vw,40px); '
               + at(NARROW, 'width: 100%;'))
    num, lab = t('clamp(22px,2.2vw,30px)', 1.05, GREEN, 300, '-0.045em'), t(12, 1.35, SLATE)
    tile = ('display: flex; flex-direction: column; gap: 4px; width: 33.333%; box-sizing: border-box; padding: 14px 16px; border-radius: 16px; box-shadow: 0px 20px 40px -24px rgba(2,40,66,0.5); ' + GLASS
            + '@media(--mobile){padding: 10px;}')
    stats = ''.join(box(f'bs{i}', p(f'bs{i}n', f('stat' + s), num, wpl='num') + p(f'bs{i}l', f(f'stat{s}_label'), lab, wpl='num-label'), tile, wpl='stat') for i, s in enumerate(('', '_2', '_3')))
    right = box('b-r', image('b-img', FEATURED, COVER + 'object-position: 62% 28%; ', wpl='thumb') + image('b-img-f', THUMB, COVER + 'object-position: 62% 28%; ', wpl='thumb-fallback')
                + p('b-new', 'Featured · New', CHIP + 'position: absolute; z-index: 2; left: 14px; top: 14px; height: 30px; padding: 0px 14px; background-color: rgba(2,59,92,0.45); backdrop-filter: blur(20px) saturate(180%); '
                    'box-shadow: inset 0px 0px 0px 1px rgba(255,255,255,0.45); ' + white(12, 1.2, 500))
                + box('b-stats', stats, 'position: absolute; z-index: 2; left: 14px; right: 14px; bottom: 14px; width: auto; display: flex; flex-direction: row; align-items: stretch; gap: 8px;'),
                'position: relative; width: calc(50% - 20px); min-height: 340px; margin: 10px; border-radius: 16px; overflow: hidden; '
                '&::after{content: ""; position: absolute; top: 0px; left: 0px; right: 0px; bottom: 0px; z-index: 1; background-image: linear-gradient(0deg, rgba(2,30,48,0.55), rgba(2,30,48,0) 55%);}'
                + at(NARROW, 'width: calc(100% - 20px);'))
    return box('banner', left + right, (
        'display: flex; flex-direction: row; justify-content: space-between; align-items: stretch; position: relative; overflow: hidden; width: 100%; border-radius: 24px; text-decoration: none; '
        + BAND + f'box-shadow: 0px 40px 90px -40px rgba(2,40,66,0.5); transition: transform {EASE}, box-shadow {EASE}; {FOCUS} &:hover{{transform: translateY(-3px); box-shadow: 0px 50px 100px -36px rgba(2,40,66,0.6);}}'
        + at(NARROW, 'flex-direction: column;')), link=URL, wpl='banner')


# ---- archive -------------------------------------------------------------------------------------------------------------
def archive():
    h1 = 'clamp(56px,8vw,112px)'
    crumbs = box('crumb', p('c1', 'Resources', t(13, 1.5, MUTE)) + p('c2', '/', t(13, 1.5, MUTE)) + p('c3', 'Case studies', t(13, 1.5, INK)),
                 'display: flex; flex-direction: row; gap: 10px; width: 100%;', tagname='nav', attrs=[('aria-label', 'Breadcrumb')])
    copy = box('hero-c', crumbs
               + h('h1', 'h1', 'Case <span>studies</span>', t(h1, 0.98, INK, 300, '-0.055em') + at(BPS, f'font-size: {h1}; line-height: 0.98;'), cls=['heading-main'], wpl='h1')
               + box('hero-p', p('lead', 'Strategic insights, perspectives, and industry trends', t('clamp(20px,2vw,24px)', 1.35, INK, 400, '-0.02em') + 'text-wrap: balance;')
                     + p('intro', 'Each example shared here highlights how the right strategy, team, and tools can turn operational hurdles into long-term wins.', t(17, 1.7, SLATE)),
                     'display: flex; flex-direction: column; gap: 12px; width: 100%; max-width: 480px;')
               + box('hero-b', pill('cta1', 'Browse case studies', '#library', BLUE, DOWN) + pill('cta2', 'Talk to a billing expert', DEMO_URL, BLUE),
                     'display: flex; flex-direction: row; flex-wrap: wrap; gap: 14px; width: 100%;'),
               'position: relative; z-index: 1; display: flex; flex-direction: column; align-items: flex-start; gap: 26px; width: 100%; max-width: 580px; ' + at(PHONES, 'max-width: 100%;'))
    photo = image('hero-i', {'id': MEDIA['hero']['id'], 'alt': ''},
                  'position: absolute; z-index: 0; top: 0px; right: 0px; width: 66%; height: 100%; max-width: none; object-fit: cover; object-position: 60% 4%; '
                  + at(NARROW, 'width: 100%; height: 440px; right: 0px; object-position: 58% 8%;'), wpl='hero-photo')
    row = box('hero-row', copy + box('slot-hero', '', 'position: relative; z-index: 2; width: 240px; flex-shrink: 0;'),
              'position: relative; z-index: 1; display: flex; flex-direction: row; justify-content: space-between; align-items: flex-end; gap: 40px; width: 100%; box-sizing: border-box; padding: 0px 40px; '
              + at(NARROW, 'flex-direction: column; align-items: flex-start; padding: 0px;'))
    hero_ = section('s-hero', photo + row, 'justify-content: center; min-height: clamp(600px,52vw,720px); padding-top: 56px; padding-bottom: 72px; overflow: hidden; '
                    + at(NARROW, 'min-height: 0px; padding-top: 380px; padding-bottom: 40px;'))
    featured = section('s-feat', p('feat-e', 'Featured · Newest', 'display: flex; flex-direction: row; align-items: center; gap: 16px; white-space: nowrap; width: 100%; ' + EYE
                                   + '&::after{content: ""; flex-grow: 1; height: 1px; background-color: rgba(3,103,161,0.12);}') + box('slot-banner', '', 'width: 100%;'),
                       'gap: 24px; padding-top: 40px; padding-bottom: 56px;')
    head = box('lib-h', box('lib-l', p('lib-e', 'All case studies', EYE)
                            + h('lib-t', 'h2', 'Real results, <span>real practices</span>', t('clamp(32px,3.8vw,48px)', 1.12, INK, 300, '-0.04em') + at(BPS, 'font-size: clamp(32px,3.8vw,48px); line-height: 1.12;'), cls=['specialties-heading'], wpl='h2'),
                            'display: flex; flex-direction: column; gap: 14px; width: 50%; ' + at(NARROW, 'width: 100%;'))
               + p('lib-p', 'Take a look at how we partner with healthcare organizations to deliver result-driven revenue cycle solutions that lead to real financial growth.',
                   t(16, 1.7, SLATE) + 'width: 47%; ' + at(NARROW, 'width: 100%;')),
               'display: flex; flex-direction: row; justify-content: space-between; align-items: flex-end; gap: 24px; width: 100%; ' + at(NARROW, 'flex-direction: column; align-items: flex-start;'))
    library = section('s-lib', head + box('slot-grid', '', 'width: 100%; display: flex; flex-direction: column; gap: 24px;', wpl='slot-grid'), 'gap: 24px; padding-top: 56px; padding-bottom: 56px;', anchor='library')
    return el('e-flexbox', 'page', hero_ + featured + library + callback(), {}, (
        f'display: flex; flex-direction: column; align-items: stretch; gap: 0px; width: 100%; padding: 0px; background-color: {WASH}; '
        'background-image: radial-gradient(60% 900px at 85% 0px, rgba(156,216,246,0.18), transparent 70%), radial-gradient(50% 900px at 0% 0px, rgba(156,216,246,0.28), transparent 70%);'), wpl='page')


def payload(which, pid, dry=False):
    whp.b = whp.B()
    xml = {'hero': hero, 'card': card, 'banner': banner, 'archive': archive}[which]()
    b = whp.b
    cfg = json.loads(json.dumps(b.cfg).replace('"data-wpl"', '"data-csl"'))
    return {'post_id': pid, 'xml_structure': xml, 'element_config': cfg, 'style': b.style, 'classes': b.classes, 'mode': 'replace_children', 'dry_run': dry}


def loop_grid(eid, template, posts, cols, offset=0, only=None):
    """Loop Grid of case studies, newest first; `only` = show just this post."""
    g = wpa.loop_grid(eid, template, posts, cols, offset); s = g['settings']
    s.update(post_query_post_type='case-study', nothing_found_message_text='New case studies are on the way.')
    if only:
        s.update(post_query_post_type='by_id', post_query_posts_ids=[str(only)])
    return g


HELPER = open(os.path.join(HERE, 'helper.html')).read()
